# Fetch Stage

Discover candidate papers, assign relevance scores, and prepare accepted papers for parsing.

**Input:** external sources (arXiv, ACL Anthology, ISCA, OpenReview, citation graph)
**Output:** `raw/metadata/{id}.json` (status: accepted/rejected/review), `raw/papers/{id}.pdf`

See also: [docs/design/fetchers.md](design/fetchers.md), [docs/citation-discovery.md](citation-discovery.md), [docs/schemas/metadata.md](schemas/metadata.md)

---

## Fetch Scripts (`scripts/fetch/`)

| Script | Source | Notes |
|--------|--------|-------|
| `arxiv.py` | arXiv API (keyword search) | cs.SD, eess.AS, cs.CL |
| `arxiv_oai.py` | arXiv OAI-PMH (date range) | bulk harvest |
| `acl.py` | ACL Anthology | proceedings scrape; `--events emnlp-2026 ijcnlp-2026` fetches one event's volumes plus its co-located Findings and workshops; `--include-ids FILE` writes hand-triaged keyword misses (the keyword filter is tuned for arXiv's speech categories and drops much in-scope work on general-NLP venues, so triage the dropped speech-word titles by hand) |
| `isca.py` | ISCA archive | Interspeech, ASRU, SLT |
| `openreview.py` | OpenReview API | ICLR, NeurIPS |
| `citation_discovery_fetch.py` | `raw/citation_index.json` | citation-graph candidates |

Each fetcher writes `raw/metadata/{id}.json` with `status: pending` for new papers. Duplicates
(same arXiv ID or near-identical title) are skipped; check before adding to avoid re-ingesting.
Run `uv run scripts/discover/citation_index.py` after parse batches to rebuild `citation_index.json`.

### arXiv fetch coverage (user, 2026-12-26)

arXiv windows are dated in UTC (`arxiv.py` queries `submittedDate` in GMT from 00:00:00 to
23:59:59; `arxiv_oai.py` harvests by UTC record datestamp, both ends inclusive), so contiguous
windows leave no clock-time gap. The gap is announcement: a paper becomes visible one to three days
after submission (longer over weekends and arXiv's holiday breaks), a moderation hold can surface it
weeks later with its original submission date, and a late cross-list adds it to cs.SD/eess.AS after
the period was fetched. Two dates per arXiv source, kept in `STATUS.md` ("arXiv fetch coverage"),
cover this:

- **Fetched through**: the end date of the latest fetch window.
- **Settled through**: the latest date covered by a fetch that ran at least 14 days after that date,
  that is the earlier of the window end and the run date minus 14 days, taken over all runs. It
  can be rebuilt from `raw/fetch_log.jsonl` (run timestamp plus window), but that file is local and
  gitignored, so the `STATUS.md` table and a `fetch` line in `raw/pipeline_log.md` (windows, counts,
  both dates) are the tracked record.

Rules:

1. Every arXiv fetch starts the day after **settled through**, not fetched through, and passes an
   explicit end date (never an open-ended "until today", which also falls back to the machine's
   local date). The overlap costs nothing: existing IDs, rejected ones included, are skipped.
2. At quarter close, after the quarter's ingestion, run one closing re-fetch of both sources from
   settled through (`docs/ingest-protocol.md` section 10). The quarter's arXiv fetch counts as closed
   once settled through reaches its last day; when the closing check runs within 14 days of the
   quarter end, the next quarter's first fetch rechecks the unsettled days.
3. A paper the re-fetch finds after the quarter was integrated is a late addition to a closed
   quarter (BACKLOG "Late additions to closed quarters"): ingested with its real date, integrated
   through the corrective queue, published snapshots unchanged.
4. After every arXiv run, update both dates in `STATUS.md` and log a `fetch` line.

Venue fetchers (ACL Anthology, ISCA, OpenReview) fetch whole events, not date windows; a top-up
re-fetches the whole event.

---

## Filter Workflow

Run by the `speech-generation-filter-agent`. Processes all `status: pending` papers.

1. Read title and abstract from `raw/metadata/{id}.json`.
2. Assign `relevance_score` (0.0–1.0) based on fit to TTS / VC / SCA (see [vocabulary](schemas/vocabulary.md) for task definitions).
3. Write updated metadata:
   - `score > 0.70` → `status: accepted`
   - `score 0.40–0.70` → `status: review`; append to `raw/review_queue.md`
   - `score < 0.40` → `status: rejected`
4. Set `relevance_note` and `task` fields.
5. Log: `- filter | {source} | {N} accepted, {M} review, {K} rejected` to `raw/pipeline_log.md`.

**Review queue format** is defined in [docs/schemas/metadata.md](schemas/metadata.md#review-queue-format-rawreview_queuemd).
After marking a decision in the review queue, update the metadata JSON `status` field manually.

---

## Paper Dates

Every fetcher records `preprint_date` (arXiv v1), the fetched arXiv version (`arxiv_version`,
`version_date`) and `conference_date` (proceedings date, null if not peer reviewed), then derives `published_date`, `year`, and `month`
with `lib.paper_dates.apply_date_rule`: `published_date = conference_date` if set, else the
optional `journal_date` (peer-reviewed journal paper), else `version_date`, else `preprint_date`.
`scripts/parse/download_pdfs.py` re-pins the version to what it downloads. An `arxiv_comment`
such as "Accepted by <journal>" is a cue to look up the journal date. When a proceedings record is matched to an existing arXiv record, set
`conference_date` on the existing record and re-apply the rule. On a venue's first fetch of a new
year, spot-check that its date table yields real dates rather than `-01` placeholders. Validate
with `.venv/bin/python scripts/health_check.py --module metadata`. Spec:
[schemas/metadata.md](schemas/metadata.md#paper-dates).

---

## Citation Discovery Workflow

Surfaces candidate papers from the corpus citation graph that are not yet in the corpus. The
standard form is the per-quarter refresh run at each quarter close
(`scripts/discover/citation_quarterly_top.py`; procedure in
[citation-discovery.md](citation-discovery.md#quarter-close-refresh)); the steps below are the
general threshold variant.

1. Read `raw/citation_index.json`.
2. Filter to `in_corpus: false` entries, sorted by `citation_count` descending.
3. Surface candidates cited by ≥3 corpus papers (or top 20 if fewer reach that threshold).
   For each: title, arXiv ID or DOI, citation count, citing corpus papers.
4. Present to user for approval. Approved candidates get a `raw/metadata/{id}.json` with
   `status: pending` and `discovery_source: citation-discovery`.
5. Run filter workflow on approved candidates. Foundational papers (WaveNet, VITS, HiFi-GAN,
   VALL-E, etc.) should score high regardless of publication date.
6. Set `ingest_tier` (1 = full page, 2 = lightweight stub) based on relevance and corpus role.
7. Log: `- discover | {N} candidates surfaced, {M} added as pending` to `raw/pipeline_log.md`.

---

## PDF Download

After filtering, download PDFs for all `status: accepted` papers that lack `pdf_path`:

```bash
source .venv/bin/activate
python scripts/parse/download_pdfs.py
```

Downloaded PDFs land in `raw/papers/`. The metadata field `pdf_path` is updated on success.
Failed downloads are recorded in `raw/download_log.jsonl`.

---

## pipeline_log.md Entries

All fetch-stage operations log to `raw/pipeline_log.md` (infra-facing, never rendered on site).
Entries go under a `## YYYY-MM-DD` section, newest section at top.

```
- filter | {source} | {N} accepted, {M} review, {K} rejected
- discover | {N} candidates surfaced, {M} added as pending
- review | {source} | {N} borderline resolved → {X} accepted, {Y} rejected
```
