# Ingest Protocol

The operating procedure for an ingestion session: what the main session does, what the ingest
agent does, what is verified by hand after every paper, and how a session starts and ends. It is
the canonical reminder of "how we ingest". Read it at the start of every ingest session.

This file orchestrates; it does not duplicate the specifications it points to:

| Concern | Authority |
|---|---|
| Page template, field rules, tagging rules, agent steps | `.agents/skills/speech-generation-ingest-agent/SKILL.md` (Tier 2: `...-lightweight-ingest-agent`) |
| Prose style, claim wording | [writing-style.md](writing-style.md) |
| Frontmatter schema, dates, duplicates and later versions | [schemas/metadata.md](schemas/metadata.md) |
| Controlled vocabulary | [schemas/vocabulary.md](schemas/vocabulary.md) |
| Generation provenance block | [schemas/generation.md](schemas/generation.md) |
| Stage overview and templates | [content.md](content.md) |
| Quarter-specific counts, queue, log | the active session doc (currently `Q4_2026_INGESTION_SESSIONS.md`) |

**Maintenance.** Update this file whenever the procedure changes or a new recurring issue class
is confirmed (see [Recurring issue classes](#recurring-issue-classes)). It is tracked in git and is
part of the session wrap-up: if the session taught us something about the procedure, change it
here before committing. If a rule here conflicts with an unreviewed memory or chat, this file wins;
if it conflicts with a schema or SKILL.md, fix whichever is wrong in the same commit.

---

## 1. Session start

1. `git status` in the infra repo and in the content repo (`python3 scripts/resolve_wiki_dir.py`).
   Preserve unrelated uncommitted changes. If the resolver fails, stop and report.
2. Read `STATUS.md`, the active section of `BACKLOG.md`, and the active session doc's
   "Next Session: Resume Here" and Manual Verification Queue. If `STATUS.md` is stale, say so.
3. Re-derive the counts from files, not from chat or memory (script in the session doc's Progress
   section). Verify the page count with `grep -c '^| \[\[' papers/index.md` in the content repo.
4. If worktrees are in use, check the trunk checkout for unpushed commits from a sibling stream
   (`git log HEAD..origin/main`, `git status`) before any later merge.
5. Activate tooling: use `.venv/bin/python` directly (background shells do not keep `activate`).
6. Pre-select the candidate list (section 2) and confirm it with the user before launching anything.
7. Check plan usage with `python3 scripts/check_limits.py` (one tiny Haiku call; prints the 5-hour
   and weekly windows with reset times; exit 0 below `--stop` (default 0.85), 2 at or above it, 1 on
   error). Overage is disabled at org level, so 100% of either window stops work. A Tier 1 page can
   move the weekly figure several points, so re-check between papers when near the threshold.

## 2. Candidate selection

- Select by canonical `published_date` in `raw/metadata/{id}.json`, **never by arXiv ID prefix**.
  `scripts/ingest/ingest_queue.py --from {start} --to {end} [--extra {ids}]` prints the queue in that order
  with pre-flight flags (unparsed, ACL record without `url_preprint`, venue, peer-reviewed PDF on
  disk, acceptance comment); `--extra` adds late additions re-dated into closed quarters.
  Mismatches in both directions are common.
- Only `status: accepted` with a parsed paper (`raw/parsed/{id}/`). Never ingest `pending`,
  `review` or `rejected` without explicit instruction.
- Skip dedup pointers (`wiki_page_id` set) and records marked `is_duplicate`.
- Apply the peer-reviewed-version rule before selecting the queue. A verified proceedings or
  journal version fully re-dates a paper that is absent from all top-level claim YAMLs. If the
  canonical ID already occurs in a claim YAML, preserve `published_date`, year, and month while
  recording the peer-reviewed venue/date/link and page note. Claim membership, not ingest status,
  is the freeze authority. Never infer acceptance from “submitted to” prose.
- **Proceedings check at pre-flight.** When a candidate's `arxiv_comment` says "accepted to"
  a venue, verify the authoritative proceedings landing page, identity, and venue date. Match
  titles and authors because camera-ready titles can change. An acceptance comment is a discovery
  signal, not sufficient evidence for mutation. Once verified, apply the rule above before the
  paper enters a quarterly queue. A missing proceedings record is not evidence of absence: the
  ISCA fetch keeps only titles that pass the keyword filter, so match against the full proceedings
  index (`isca.scrape_index`), not against fetched records (6 Interspeech 2026 papers, 2026-11-11).
  For Springer, IEEE and other DOI-registered proceedings, query Crossref
  (`api.crossref.org/works?query.bibliographic=...`) and match title and authors; the Crossref
  `published-online` date of the volume is the proceedings date (SPECOM `2607.05250`, 2026-11-14).
  Unverifiable acceptance comments stay on the arXiv date (NCMMSC `2607.17615`, user 2026-11-14).
  - **Pending acceptances** (proceedings not yet published or not verifiable: SLT, ISCSLP,
    NCMMSC, AACL-IJCNLP 2026; EMNLP 2026 left this list on 2026-12-01, when its proceedings were
    found on the ACL Anthology a month after the conference, so recheck the venue's event page
    before treating any acceptance as pending) keep the preprint card and end Field Significance with one sentence:
    "The authors state that the paper is accepted to X; this page summarizes the arXiv preprint."
    (`2608.23791` precedent). A non-archival workshop names itself as such ("accepted to the
    non-archival SALMA Workshop at EMNLP 2026", CVSS-X `2609.13413`, 2026-11-26).
  - **OpenReview-gated venues** (COLM, ICLR, ICML): when scripts cannot verify an acceptance, ask
    the user to check the venue's accepted-paper list in a browser and give the conference start
    date; on confirmation set `conference_date` and `peer_reviewed_venue`, re-apply the date rule
    (the paper may leave the quarter) and log `review | re-dated` (COLM 2026 `2609.18677`, start
    2026-10-06, Q3 -> Q4; user, 2026-11-26). Refill the batch from the reserves. Give the user the
    title, first authors and arXiv link of each paper to look up, and ask for the forum link.
    Once verified (user, 2026-12-19): a camera-ready arXiv PDF (page-1 footer "40th Conference on
    Neural Information Processing Systems (NeurIPS 2026)" or "Published as a conference paper at
    COLM 2026") is presented as the conference version, as for ICML: `venue`/`venue_type` set,
    `url` and `url_peer_reviewed` the forum, `url_preprint` arXiv, `source_ids.openreview`, conference
    card, no italic note (GS-Codec `2610.04651`, EchoChat `2610.04826`, VIPBench `2611.05638`,
    WaveGen `2611.12527`); an arXiv PDF still marked "Preprint." stays a preprint card with
    `url_peer_reviewed` and the italic note (`2611.18898`). When a free proceedings PDF exists
    (COLM: `proceedings.colm.cc`), switch with `use_peer_reviewed.py` instead (`2609.18677`).
    NeurIPS 2026 ran in Sydney, Atlanta and Paris: its conference date is 2026-12-07, the first
    main-conference day.
  - **ACL Anthology workshop dates:** the fetcher dates workshop volumes by month (placeholder
    `YYYY-MM-01`); page 1 of the Anthology PDF carries the workshop day ("October 28, 2026 ©2026
    Association for Computational Linguistics"). Set `conference_date` from it and re-apply the date
    rule (six EMNLP/IJCNLP-AACL 2026 workshop papers, 2026-12-19).
  - **Late additions to closed quarters** (user, 2026-12-18): a record whose verified venue date or
    corrected arXiv date falls in an already closed or integrated quarter is re-dated, ingested in the
    current sweep (`ingest_queue.py --extra`), and added to the BACKLOG item "Late additions to closed
    quarters" for the historical corrective integration; published snapshots and reports stay as
    they are.
  - A venue copyright line on page 1 with no acceptance statement is the submission template, not
    an acceptance (AAAI 2027 template on `2609.14817`, 2026-11-26). The same holds for a workshop
    running header (DCASE 2026 on `2609.25379`, 2026-11-29); scan the page-1 header lines too, not
    only notice keywords, since a keyword regex missed it.
- **Ingest the peer-reviewed version when it is known** (`schemas/metadata.md`, "Source Version at
  Ingest"; user decision 2026-11-11). Decided per paper at ingest time, not in a separate batch:
  for an arXiv-canonical candidate with a verified proceedings or journal version, run
  `scripts/ingest/use_peer_reviewed.py` (dry run, then `--apply`), re-parse with
  `batch_convert.py --ids {id}`, and tell the agent the preprint parse in
  `raw/parsed/{id}/preprint/` is context only. When the peer-reviewed PDF cannot be retrieved
  (OpenReview gate, unpublished proceedings), ingest the preprint. For a proceedings-canonical
  candidate with a known arXiv twin, set `url_preprint`. Pages already written from a preprint get
  the link and note only; never re-ingest them without the user.
  - **arXiv-canonical ACL records** that carry `source_ids.acl` but have no ACL duplicate record:
    switch with explicit flags (`--url https://aclanthology.org/{acl} --pdf-url
    https://aclanthology.org/{acl}.pdf --venue ACL --venue-type conference --date {conference date}
    --source acl={acl} --source doi=10.18653/v1/{acl}`) and confirm the proceedings notice on page 1
    of the downloaded PDF (2026-11-12, six records).
  - **ICML (OpenReview) acceptances:** an OpenReview duplicate record matching on exact title and
    authors, or the PMLR proceedings line on page 1, verifies the ICML version. Set
    `conference_date` (the ICML record date), `url_peer_reviewed` (OpenReview forum) and
    `source_ids.openreview`, then re-apply the date rule; keep the arXiv PDF as the source while the
    OpenReview PDF is gated (SpeechCombine `2607.02214`, user 2026-11-13). When that arXiv PDF is
    the ICML camera-ready (PMLR line on page 1), present the page as the ICML version: `venue: ICML`,
    `venue_type: conference`, `url` -> OpenReview forum, `url_preprint` -> arXiv, card `ICML · 2026 ·
    Conference`, no italic note (user 2026-11-14, SpeechCombine and ReGen `2607.09134`).
  - **IEEE accepted manuscripts:** an arXiv PDF whose page 1 carries only the IEEE notice ("© IEEE.
    Personal use of this material is permitted...") is not the proceedings version. When the IEEE
    Xplore PDF cannot be fetched, ingest the preprint with `url_peer_reviewed` and the italic note;
    the ICML camera-ready rule does not extend to it (StellarTTS `2607.19859`, user 2026-11-15).
  - **ACL-canonical records:** the ACL fetch leaves `source_ids.arxiv` empty. Search the arXiv
    export API by title words plus first-author surname (an exact-phrase title query misses colons
    and punctuation) and set `url_preprint` on a match (2026-11-12: 6 of 10 found).
- Pre-flight each candidate before it enters the list:
  - **ID/title dedup.** Title-match against the whole corpus, then check authors and abstract
    (retitled versions slip past title matching).
  - **OpenReview records** that duplicate an existing arXiv record: arXiv stays canonical; the
    OpenReview record is flagged `is_duplicate` and `rejected`.
  - **Later versions** (proceedings or journal version of an already-ingested paper): the ingested
    record stays canonical; mark the new record a duplicate and add the peer-reviewed link and
    italic note to the existing page. Re-date only when the canonical ID is absent from every
    top-level claim YAML. Rule: `schemas/metadata.md`, "Duplicates and Later Versions".
    Retitled versions with rewritten abstracts slip past title and abstract matching (VibeVoice ICLR
    2026 vs its tech report, abstract similarity 0.12): screen every candidate's author list against
    ingested records and compare the systems when most authors overlap. Exception: an ingested
    technical report and a later peer-reviewed paper on the same system get separate pages in their
    own quarters, cross-linked, neither a duplicate (VibeVoice precedent; `schemas/metadata.md`).
    Do not enrich an integrated page with a later version's results: integration selects by
    quarter, so the new evidence would never reach the claim YAMLs.
    Apply it with `scripts/migrate_peer_reviewed_versions.py` and a reviewed overrides YAML in
    `docs/records/` (dry run, then `--apply`); mark the later record `is_duplicate` by hand. The
    script appends its log lines to the end of `wiki/log.md` and `raw/pipeline_log.md`: move them
    into the dated section (DisCo-Speech `2512.13251`, 2026-11-12).
  - **Merging two existing pages of one paper** when both IDs already occur in claim YAMLs (user,
    2026-11-29, speech-LM survey): keep the first-ingested page; delete the other page and its
    `papers/index.md` row, update the `index.md` counts, and keep its record `status: ingested` with
    `is_duplicate`, `canonical_id` and `wiki_page_id` pointing to the kept page (the claim YAMLs and
    frozen snapshots still cite it); add `url_preprint` or `url_peer_reviewed` to the kept page, repoint
    `related_papers` on other pages, log `misc`, and add a `BACKLOG.md` item for integration to fold
    the evidence under one ID. Never edit claim YAMLs or snapshots from the ingest side.
  - **Legacy dedup pointers** are not defects: a proceedings record with `status: ingested` and
    `wiki_page_id` set points to the arXiv page, and that arXiv record carries `is_duplicate` and
    `canonical_id` back to it (MaskGCT, MoonCast, LLaMA-Omni, VITA-1.5 and others). Cite and link
    the `wiki_page_id` target.
  - **Extended/full versions** under an unrelated ID: check `arxiv_comment` for "full version of",
    "extended version", "journal version", especially when the ID prefix disagrees with
    `published_date`. Surface to the user; do not decide alone.
  - **Prior publication notices** in the PDF itself: read page 1 of `raw/papers/{id}.pdf` with
    `pypdfium2` (Docling often drops page-1 footnotes, so `paper.md` alone missed the PMLR line of
    `2606.12940`, 2026-11-15) for "preprint of", "published in", "final authenticated version",
    PMLR/proceedings or copyright notices, which `arxiv_comment` often omits. If the paper already appeared in proceedings or a journal, look up
    the date (Crossref via the DOI), set `conference_date` or `journal_date` and re-apply the date
    rule; the paper may leave the quarter (PACC `2605.18001`, ICICC 2025, 2026-10-23).
    Re-date with `lib/paper_dates.apply_date_rule` (never by hand) and log a `review | re-dated`
    line in `raw/pipeline_log.md`; metadata `venue` stays as fetched.
  - **Journal Early Access dates.** `journal_date` is the first online date. For IEEE journals
    Crossref often carries only the print issue (no `published-online`); its record `created`
    date usually matches Early Access but is not proof. IEEE Xplore blocks scripted requests, so
    ask the user to read the article page's "Date of Publication" (TBME `2606.01905`: print
    2026-08, Early Access 2026-05-19, stayed in Q2; user, 2026-10-25). On the page use
    `venue_type: journal` and the card label `Journal`.
  - **Scope doubt** (ASR/translation/diarization-only, non-speech audio, zero metrics): read the
    paper and apply the precedent chain in the session doc; surface the matching precedent
    explicitly instead of re-deciding from scratch. Speech-LM efficiency or architecture work
    evaluated only on understanding tasks with text output is rejected (FastLongSpeech 2026-07-27;
    Affinity Pooling `2604.06871`, 2026-11-12); turn-taking and end-of-turn components of spoken
    dialogue systems are accepted (Phoenix-VAD `2509.20410`; `2503.23439`).
  - **Accepted in human triage:** a record whose box is ticked `accept` in `raw/review_queue.md` is
    in scope by the user's decision even when its filter note calls it tangential. Tell the agent
    not to stop on scope; tagging and significance are still judged normally.
- **Citation-discovery records** (older foundational papers; user, 2026-11-24, "Option A"): apply
  the peer-reviewed-version rule before ingest exactly as for any record not yet in a claim YAML,
  instead of the June 2026 precedent (arXiv dates, venue only in the card's parenthesis). Verify each
  venue from page 1 of the PDF, the Semantic Scholar graph API (`api.semanticscholar.org`, `venue`,
  `journal`, `externalIds.DOI/DBLP`; it rate-limits, so pause several seconds between calls) and
  Crossref; DBLP's API sits behind a bot check, do not work around it. Three outcomes:
  - **Camera-ready already on arXiv** (venue line on page 1, or the publisher's open-access copy):
    set `venue`, `venue_type`, `conference_date`/`journal_date`, `url` and `url_peer_reviewed` to the
    landing page, `url_preprint` to arXiv; no re-parse (VQ-VAE, FastSpeech, DDPM, VITS, ESD,
    Transformer). ICLR 2014 papers have only the arXiv version: venue ICLR, `url` stays arXiv (VAE).
  - **Free proceedings PDF** (NeurIPS, PMLR, CVF, ISCA): switch with `use_peer_reviewed.py` and
    re-parse (wav2vec 2.0, YourTTS, DiT, LibriTTS-R, Conformer, NISQA, CAM++, Voicebox; ACL
    Anthology: SyncLLM). A record switched this way keeps its arXiv ID as the page ID.
  - **PDF not scriptable** (IEEE, OpenReview gate, AAAI OJS): keep the preprint, set the venue date,
    `peer_reviewed_venue`, `peer_reviewed_venue_type`, `url_peer_reviewed` (DOI, or the OpenReview
    forum checked by the user in a browser) and `source_ids`; StellarTTS card and italic note. For
    IEEE journals the Crossref record-creation date stands in for Early Access (user accepted,
    2026-11-24; no quarter impact for pre-2025 papers). The AAAI proceedings site
    (`ojs.aaai.org`) serves its free PDFs behind an Anubis bot check ("Making sure you're not a
    bot!"): a HEAD request returns `application/pdf` but a GET returns the challenge page, and
    `use_peer_reviewed.py` refuses it as "not a PDF". Do not work around it; treat AAAI as not
    scriptable unless the user saves the PDF from a browser as `raw/papers/{id}.peer-reviewed.pdf`
    (the script then skips the download) (X-Codec `2408.17175`, 2026-11-27). An arXiv comment
    that says only "submitted to X" is not an acceptance; confirm the published paper in Crossref
    before recording the venue (FunCodec `2309.07405`). An author "final version" label without
    a page-1 venue line keeps the preprint card (Matcha-TTS `2309.03199`, user 2026-11-27).
  - **Author-hosted free copies** (user, 2026-11-28): when a paywalled paper's text comes from a
    copy hosted by an author or their institution, set `url_author_copy` (schema:
    `docs/schemas/metadata.md`); the card adds `[→ Author copy]`. Never for third-party mirrors
    (PESQ's copy is on a VoIP resources site: `pdf_url` records it, the page shows only the DOI).
    Percent-encode parentheses in the URL. Ask the user for public copies of IEEE papers; they
    have no IEEE access either (STOI, PESQ, LibriSpeech).
  - **Datasets without a paper** (user, 2026-11-28): Tier 2 stub, out of integration (no
    experiments to claim from). Source text is the dataset's own page, saved verbatim as
    `raw/parsed/{id}/paper.md` with a source note and raw copies in `raw/papers/`;
    `pdf_source: dataset-page`, `url` the dataset landing page (VCTK via the DataShare REST API
    item record and README; LJSpeech from keithito.com). A title-keyword SR flag is not a tier
    decision (VCTK had been Tier 1 for "Voice Cloning" in its title).
    On the page: no metrics, claims or Key Results; card header `Dataset · {year} · Dataset Release`
    (frontmatter keeps `venue: other`), one `[→ Paper]` link to the dataset page; organization is the
    publisher or host named in the source, else "Independent Researcher" (VCTK, LJ Speech, 2026-11-29).
  Log the re-dating as `review | re-dated` lines in `raw/pipeline_log.md`; dates can move a paper
  between batches, so re-sort the list after the venue pass.
- Number the list. Show it to the user and wait for confirmation.

## 3. Cadence

Default, unless the user has most recently asked for something else (follow the latest request and
do not silently revert):

- **Tier 1 pages:** one paper at a time, never in parallel. Cleanup and QC after **each** paper
  (sections 4 to 6). One consolidated batch summary after every 4 papers, then wait for an explicit
  go-ahead.
- **Tier 2 stubs** (`ingest_tier` set; note the field is `ingest_tier`, not `tier`): groups of 4
  in parallel via the lightweight agent, go-ahead between groups, no per-paper quality pass.
- **Citation-discovery sessions** (user, 2026-11-24): each pre-selected batch holds a single tier.
  Tier 1 batches follow the Tier 1 cadence. Tier 2 batches run all 5 stubs in parallel, each agent
  writing **the page only** (Mitigation B, so parallel agents never race on `papers/index.md` or
  `log.md`); then run `cleanup.py` for each stub in sequence and `qc.py` on each. `qc.py` reports
  the required `[!info]` Citation Stub banner as "disallowed" on every stub: a false positive.
- The user may drop to one-paper-with-go-ahead mid-session. Follow it.

Batch labels (user, 2026-11-26): `Q{quarter}-b{n}`, with `n` an integer counting across the whole
quarter's sweep and never restarting per session (the Q3 2026 sweep used integers 1-14, then
letters A-M, then Q3-A to Q3-D, i.e. 31 batches; it continues at `Q3-b32`). Citation-discovery
batches keep `CD-{n}`. Paper numbers (`#`) count papers across the quarter and are separate.

Batch bookkeeping (recurring slip): before reporting a batch complete, count the actual agent
launches against the requested size, and compare the **actual IDs** to the numbered list's `#`
column, not just the count. Repeat the check as a sweep at session close.

## 4. Per paper: launch the agent

Spawn `speech-generation-ingest-agent` in the **foreground** (background agents cannot get
Write/Edit approved). The prompt is `Ingest paper {id}` plus these standing instructions. The
verbatim block, with the paper-specific note templates, is tracked in
[ingest-standing-block.md](ingest-standing-block.md) (since 2026-12-19; earlier sessions rebuilt it
in a scratch folder and lost it between sessions): change a rule there and here together. Keep them
as one standing block copied verbatim into every prompt and add only paper-specific notes; rewriting
the block per paper silently drops rules (2026-11-13: the scope stop rule and the
`architectural-novelty` definition were lost on two papers):

- Run from the infra ingest worktree: agents start in the session's own working directory, which
  may be a worktree without `raw/` data or `.venv`. Name
  `/Users/sribeiro/Documents/Coding/speech-generation-wiki/speech-generation-wiki-infra-ingest` as
  the directory for all `raw/` paths and the infra commit in the `generation` block, and
  fast-forward the session worktree to `main` first so the preloaded skill is current (2026-11-11).
- For a record switched to its peer-reviewed version (section 2), spell out the source-version
  block: primary `paper.md`, `preprint/` as context only, `url` and `url_preprint` from metadata,
  no `url_peer_reviewed` and no italic note. For the ISCA-switched Interspeech 2026 records
  (first 18 pages 2026-11-30, `2606.05739` onward) also say: verify numbers against
  `raw/papers/{id}.peer-reviewed.pdf`, not `{id}.pdf` (the preprint); card
  `Interspeech · 2026 · Conference` with `[→ Paper]` (ISCA) and `[→ Preprint]` (arXiv); Docling
  saves the ISCA logo as figure-1 in every Interspeech parse, never embed it; never list the
  rejected `interspeech-2026-NNNN` duplicate in `related_papers`. When the camera-ready drops the
  arXiv appendix (UR-BERT `2606.11681`), details taken from `preprint/` are labelled on the page as
  coming from the preprint.
- ISCA-only Interspeech 2026 records (`interspeech-2026-NNNN` canonical, 2026-12-07 onward):
  source `raw/parsed/{id}/paper.md` from `raw/papers/{id}.pdf`; card `Interspeech · 2026 ·
  Conference` with `[→ Paper]` (ISCA), plus `[→ Preprint]` only when pre-flight found an arXiv twin
  (recorded as `url_preprint` and `source_ids.arxiv`; give the record `preprint_date` and
  `version_date` from the arXiv API too, or the metadata health check fails, `-0709`). Pre-flight
  also title-matches the whole corpus: an ISCA record that is the Interspeech version of an
  already ingested page is recorded through a `docs/records/` peer-reviewed-version file and
  `migrate_peer_reviewed_versions.py`, rejected with `canonical_id`, never ingested (Phonikud
  `interspeech-2026-0604` / `2506.12311`, 2026-12-12). The migration script appends its log lines
  at the end of `raw/pipeline_log.md`: move them into the dated section at the top.
- Write to the content worktree: set
  `SPEECH_WIKI_CONTENT_DIR=/Users/sribeiro/Documents/Coding/speech-generation-wiki/speech-generation-wiki-content-ingest`
  (the resolver otherwise returns the trunk content checkout). Never write through `wiki/`.
- Mitigation B: the agent writes **the paper page only**. Do not update `papers/index.md`,
  `wiki/index.md` counts, `log.md` or metadata; the main session does that (section 5). Paper-page
  assets (0 to 2 architecture figures, only for `architectural-novelty`) are the agent's.
- Quote every date field (including `generation.date`, unquoted on 3 pages of the Q4 sweep),
  the `id` and every `related_papers` ID as strings in YAML (unquoted
  numeric IDs parse as floats; GEPARD `2609.04222`, 2026-11-14). Write list fields (`task`,
  `architecture`, `conditioning`, `training`, `field_significance.type`) bracket-unquoted.
- Use piped `[[id|Name]]` paper links in Wiki Connections (the SKILL.md template still shows the
  bare form; the bare form is only for the ID column of `papers/index.md`).
- Match `references.json` citations to corpus pages by hand: its `in_corpus` flags are stale or
  null on most real matches.
- Do not write "internal inconsistencies" on the page unless verified against the source.
- When defining a derived metric (a gap, delta or relative score), check its sign convention
  against the table.
- List every superlative written on the page ("best", "largest", "outperforms") in the closing
  summary, with the table cells that support it across all rows (a tie is not "best").
- Set `organization` from the first-page affiliations, institutions joined with " / ", and quote it;
  with no affiliation on page 1, use "Independent Researcher" (index and card alike), unless a
  funding or acknowledgement note names the host institution: then use that institution (user,
  2026-11-21, `2608.15910`: University of Edinburgh from the funding note). Before falling back,
  render page 1 (`pypdfium2`, `page.render(scale=1.5)`) and check the header for institution logos:
  logo-only affiliations are invisible to text extraction (user, 2026-11-25, AuK `2609.08936`:
  Shanghai Jiao Tong University, Tencent HY and Shanghai Innovation Institute logos). Author
  biographies at the end of a journal-template paper are also an accepted source when page 1 holds
  only template text, such as the IEEE "produced by the IEEE Publication Technology Group" footnote
  (user, 2026-12-14, `2609.34524`: Kyungpook National University from both biographies).
- Later corpus papers that build on the paper (Wiki Connections, mostly citation discovery): the
  main session greps `papers/*.md` in the content worktree for the ID and the system name, reads
  the matching lines, and pastes the relevant quoted lines into the prompt. The agent's permission
  check can deny it reading other paper pages (SyncLLM `2409.15594`, 2026-11-27: generic
  "discusses X" bullets that had to be rewritten by hand).
- Link systems the paper evaluates as baselines when they have pages, even if the reference list
  omits them (OmniVoice on PashtoTTS-Bench; WavTokenizer and SpeechTokenizer on the WER Trap).
- Card label and `venue_type` follow metadata and convention: arXiv preprints and technical
  reports are `Preprint`; ACL pages read `ACL · 2026 · Conference` (main) and
  `ACL 2026 (Findings) · 2026 · Conference`; a workshop page names the workshop with its year (`SIGUL 2026`,
  `NLPAICS 2026`) when metadata holds the placeholder `workshop`.
- Card authors are surnames only (`**Surname et al.**`, `**Surname and Surname**`, `**Surname**`):
  agents wrote first names on 3 of 5 pages without the rule (2026-12-20, Q4 batch 2).
- Spell out the callout limit in the prompt: two at most, the abstract card included; only
  `[!abstract]`, `[!tip]`, `[!important]`, `[!warning]`, never `[!note]`.
- Stop and flag, do not write, if the paper is scope-ambiguous. Agents sometimes write the page
  anyway and cite a precedent (`2606.14004`, 2026-10-31); treat that as a flag and confirm with the
  user in the batch summary.
- When Docling garbles a table (split or lost row labels, merged rows, swapped table numbers), read
  the PDF text with `pypdfium2` from `.venv` (`raw/papers/{id}.pdf`) and resolve it; never leave a
  "check against the PDF" note on the page.
- Never mention the parsing pipeline on the page (Docling, "parsed text", parse table labels); cite
  tables by the numbers printed in the PDF (`2610.07524`, 2026-12-20: "labelled Table 2 in the
  parsed text").
- Take every fact on the page from the paper itself, never from a model card or project page
  (Irodori-TTS architecture taken from its model card, `2609.17234`, 2026-11-29).
- Never link a corpus page on a guess that a product or API is that model (CN-NewsTTS: the
  `mimo-v2.5-tts` API is not evidence of MiMo-Audio `2512.23808`).
- Agent runtimes vary widely: most take 2-7 minutes, some 45 minutes to 3 hours (2026-10-31).
  Wait for the foreground agent; do not relaunch.
- Quote the `field_significance.type` definitions from the SKILL.md table rather than paraphrasing:
  a new training objective on an unchanged architecture is `architectural-novelty` (user,
  2026-11-13, LLM-Codec `2604.17852`).
- A `dataset-contribution` whose dataset is only promised (released "upon acceptance", not yet
  available) rates at most `moderate` until it is released; raise it at a later review once it is
  (Emilia2 `2611.13614`, user 2026-12-26).
- Emit `INGEST_RESULT` JSON including `review_flags` only when a precision-gate judgment call
  (claims, `field_significance`, concept scope, vocabulary gap) is genuinely uncertain.

Tell the user which paper is running. Do not start the next paper until section 5 and 6 are done.

## 5. Per paper: main-session cleanup (before the next paper)

All of these target the content worktree. `scripts/ingest/cleanup.py` does steps 1 to 4 in one
idempotent run, taking provenance from the page's `generation` block (it refuses a page without a
version-2 block, which covers step 5):

```bash
.venv/bin/python scripts/ingest/cleanup.py {id} --org "Org A / Org B" --wiki-dir "$WIKI"   # --dry-run to preview
```

What it does, and what to check in its output:

1. **Index row.** Add the row to `papers/index.md`:
   `| [[{id}]] | [{title[:55]}](papers/{id}.md) | {org} | {venue} | {year} | {tasks} | {architectures} | {date} |`
   - ID column is the bare `[[id]]`.
   - Title hard-cut at 55 characters (`title[:55]`, deliberate; mid-word cuts are expected), never
     the full title.
   - **Org filled by hand** (`organization` is null on nearly every 2026 record; take it from the
     page or PDF first page). Include every task tag. Exactly one row per ID.
   - The row's tasks come from the page's `task`, not from metadata; when the agent corrects the
     filter-assigned `task` (adds `evaluation`, drops `VC` or `multilingual`), the index follows the
     page and metadata `task` stays as fetched (2026-11-13).
2. **Counts.** Fix all three paper-count occurrences in `wiki/index.md` (abstract callout, "Browse
   the Papers" line, "Browse all N papers" link). The sole authority is
   `grep -c '^| \[\[' papers/index.md` (also `ls papers/*.md | grep -v index.md | wc -l`; they should
   match). Agents' counts and the bundled counter script drift in both directions.
3. **Log.** Append to `wiki/log.md` in the correct dated section (regex section insertion, never
   append-to-end-of-file):
   `- ingest | {id} | {title} | {venue} {year} | runtime: {runtime} | provider: {provider} | model: {model}`
4. **Metadata.** `raw/metadata/{id}.json`: `status: ingested`, `ingested_date`, and a
   `generation_history` entry. Pipeline-state fields only; never alter what a paper says.
5. Confirm the page's `generation` block is version 2 with runtime, provider, exact model ID,
   logical agent, date and infra commit.

## 6. Per paper: QC

Run the scoped health check plus the scripted checks below against the content worktree. Every
`health_check.py` run, scoped or corpus-wide, needs `--wiki-dir "$WIKI"`: without it the script
reads the stale `wiki/` submodule (2026-11-15: a batch-end run checked 1,099 pages instead of the
worktree's 1,135):

```bash
.venv/bin/python scripts/ingest/qc.py {id} --wiki-dir "$WIKI"
.venv/bin/python scripts/ingest/numchk.py {id} --wiki-dir "$WIKI"
```

`numchk.py` lists every decimal on the page that is not in the PDF text (peer-reviewed PDF and
preprint both searched; paper IDs and DOIs skipped): each hit is a derived number, a rounding, a plot
reading, or a value quoted from another corpus page, to check by hand.

It prints the health check result, a frontmatter summary to read, and a list per check; an
empty list means nothing was found. It covers quoting, the concept count, callouts, em dashes,
"SCA" in prose, bare links, stray `[[`, citation integrity, adoption language, leaked instructions,
"inconsistency" claims and the index row and counts. Then verify the actual file yourself: the
judgment items below (tag scope, significance, numbers against the source) are not scriptable. Treat every statement in the agent's closing summary
("clean", "not tagged", "count updated") as a hypothesis, including its defence of a format as
intentional. Checks the health check does not (fully) cover:

**Structure and format**
- At most two callouts per page, the abstract card included (`writing-style.md`). A high or
  foundational paper's `[!tip]`/`[!important]` therefore leaves no room for a `[!warning]`; put the
  critical limitation first in Limitations as prose.
- Wiki Connections bullets follow the template exactly: `- [[id|Name]] — description`, with no
  extra parenthetical between the link and the separator.
- No `[[` outside real wikilinks, including inside math: Quartz parses it as a link. Write matrices
  with `\begin{bmatrix}` instead of nested brackets.
- Abstract callout is `[!abstract]`, never the same type as the Field Significance callout
  (`[!tip]` for high, `[!important]` for foundational). Only `[!abstract]`, `[!important]`,
  `[!tip]`, `[!warning]` appear in the body; no `[!note]`.
- No leaked instruction text (e.g. `**Grounding rule:**`) visible in prose.
- YAML: dates and `id` quoted; `task` in bracket-unquoted form (`task: [TTS, evaluation]`).
- Claims: bold role prefix (`**supports:**`, `complicates`, `contradicts`, `refines`) plus a
  `> *Evidence:*` blockquote with a section citation. Named sections need the `§` prefix
  (`*(§Limitations)*`).
- Wikilinks in prose are piped `[[id|Name]]`; fix every `wikilink_format` warning rather than
  suppressing it. No em dashes in page prose (template separators are fine: `- [[link|Name]] — description` in
  Wiki Connections bullets and the `{level} — ` opening of Field Significance). In prose write "spoken conversational
  agents" or "speech LMs", never "SCA" (frontmatter tag only). No "cited by N papers".
- Figures: Interspeech Docling output often picks up the ISCA logo as figure-1; look at the image
  before embedding.

**Citations**
- Every cited paper ID exists on `papers/index.md` (canonical IDs can differ from arXiv IDs, for
  example F5-TTS is `2025.acl-long.313`).
- `accepted`-but-unwritten: keep the ID in `related_papers`, de-link in prose. `rejected`: remove
  entirely (mention unlinked if needed).

**Content judgment**
- No unsupported adoption claims ("de facto", "dominant", "widely adopted", "has become") in Field
  Significance or Wiki Connections.
- `field_significance.type` is plausible (no `empirical-benchmark` on a system paper, no
  `architectural-novelty` on engineering integration).
- Inference-time controls shown only as pitch tracks or spectrograms, with no measurement, do not
  earn `prosody-control` (Glow-TTS temperature and duration scaling, user 2026-12-16; ZONOS2
  precedent).
- Single-author or single-language automated benchmarks without human evaluation sit at `low`
  even when their cautions are useful (PSP `2604.25476`; PashtoTTS-Bench `2605.26978` and NLPAICS
  `2026.nlpaics-1.18`, user 2026-10-25). Larger benchmarks with uptake potential stay `moderate`.
  The same applies to system papers whose evaluation is single-language and automatic-only,
  even with released weights (Sarashina2.2-TTS `2606.25369`, user 2026-10-31).
- Every metric traces to a table or figure; missing values are `"not reported"`.

**Tagging**
- `related_concepts` includes the concept slug for every `task` tag (`singing`, `VC`, `codec`,
  and so on) **and** every architecture-derived tag, in both directions. A
  `related_concepts_complete` warning is a fix-now item; it does not cover architecture tags.
- `related_concepts`: at most 6 slugs (hard cap, user 2026-10-20); 3-6 is the target, but scope
  wins over the minimum (user, 2026-10-21): never pad with an out-of-scope slug, and 1-2 slugs are
  fine when that is all that qualifies (common for benchmarks and narrow system papers). When more
  than 6 qualify, drop slugs that describe frozen or inherited components first (an architecture
  tag can stay in `architecture` without its slug), and keep evidence concepts such as
  `subjective-evaluation`. Below the cap, a frozen component keeps its slug only when it is on the
  TTS side and central to the evaluated output (a frozen acoustic model or AR backbone that a TTS
  paper adapts or steers), and the page says it is frozen (user, 2026-10-22, Tibetan-TTS
  `2605.02496`; SAE emotion control `2606.01479`). An inherited decoder inside a speech LM or
  dialogue system that the paper never touches does not earn its slug (user, 2026-10-25,
  Sympatheia `2606.00851`: GLM-4-Voice's flow-matching decoder, no `flow-matching`); it can stay
  in `architecture`.
  A frozen backbone reused unchanged from another published system, under a contribution that
  sits elsewhere (a style refiner, an input pathway), does not earn its slug either, even when it
  produces every output (user, 2026-12-13: direction-following TTS `interspeech-2026-0919` without
  `transformer-enc-dec-tts`; Poly-InstructTTS `interspeech-2026-0930` without `flow-matching`, CosyVoice 3
  FM reused); a component the authors trained themselves keeps it (`interspeech-2026-2150`, own
  VITS-type QuickVC, `gan-vocoder`).
- Empty `related_concepts` (user, 2026-12-13): an empty list signals a gap in the tag inventory, not
  a page without a concept. Tag the closest existing slug instead, and say in the Wiki Connections
  bullet what the page contributes to it (`interspeech-2026-1443` +`fine-tuning`, zero-metric process
  paper; `interspeech-2026-1777` +`multilingual-tts`, benchmark of public checkpoints across languages).
  Gaps are collected in "Candidate Concepts and Tags" in `BACKLOG.md` (with the older detail under
  "Tag Schema Audit"). Ingest never adds a new slug or task term: record the paper as a candidate and
  queue it; promotion happens only at the quarter gate before integration (user, 2026-12-24). `fine-tuning` is a valid slug
  (vocabulary "Training Paradigm", concept page exists); agents have called it invalid (2026-12-13) and skipped it because the skills' allowed list omitted it, which was fixed 2026-12-28 (listed in the ingest, lightweight-ingest and review skills, with a usage rule: the paper's contribution is adapting a pretrained model; drop it first under the cap).
- VITS is tagged `architecture: [VAE, GAN]` with `gan-vocoder` in `related_concepts` when the
  paper trains or fine-tunes it (user, 2026-10-22; older VITS pages are not backfilled).
  Normalizing-flow acoustic models have no architecture term of their own. A duration-based
  non-autoregressive model of the FastSpeech family (Transformer encoder plus duration predictor)
  takes `transformer-enc-dec` and `transformer-enc-dec-tts` whatever its decoder, as Grad-TTS
  (diffusion) and Matcha-TTS (flow matching) do; Glow-TTS `2005.11129` follows them (user,
  2026-12-16).
- `gan-vocoder` (user, 2026-10-24): tag it when the paper trains a standalone GAN vocoder (WaveNeXt 2
  `2605.25506`; FMelCodec `2605.25669` retraining HiFi-GAN; CosyEdit2 `2605.25930` training
  BigVGAN), or when a codec/VAE decoder's adversarial training is part of the paper's own
  contribution or is ablated (Target-KL `2605.17085`, CQT discriminator ablated). A codec or VAE
  whose GAN losses are inherited unchanged from a standard recipe (DAC, Stable Audio, Vocos) lists
  `GAN` in `architecture` without the slug (PoDAR, ClariCodec, AffectCodec). Existing codec pages
  (EnCodec, BigCodec and others carry it) are not backfilled.
- Concept-tag scope: a tag is legitimate only if the paper's own method performs or is evaluated
  on the concept, not merely discusses, contrasts or defers to it. Check the concept's scope note
  and the paper's Limitations section.
- Rules to apply specifically:
  - `VC` task: dedicated VC system plus VC-specific metrics; zero metrics fails the bar. An
    off-the-shelf VC system qualifies when the converted speech itself is the object of measurement
    (acoustic before/after analysis, listeners judging converted audio), not when VC is only a
    preprocessing step (user, 2026-10-21, `2026.dialres-1.18`).
  - Evaluation papers that only score existing systems do not earn those systems' concepts
    (TTS-PRISM, SpeakerSleuth, EchoMind `emotion-synthesis`), except `spoken-language-model` for
    benchmarks of speech LMs. A paper that evaluates how to measure a concept does earn it (The False
    Resonance `2604.26347`, `emotion-synthesis`; user, 2026-10-21), but only when it actually
    measures that concept's system output: a protocol calibrated on human speech alone does not
    (`2606.31055`, `speech-to-speech` dropped; user, 2026-10-31). A concept also needs evaluated
    evidence: an unevaluated control (ZONOS2 `2606.24320` rate tokens, no `prosody-control`) or a
    benchmark that reuses existing scorers without validating them (no `evaluation-metrics`) does
    not earn the slug (user, 2026-10-31). Newly proposed metrics that are never validated against
    human judgment do not earn `evaluation-metrics` either (GRAFT `2607.02633`; SPEARBench
    `2607.05365` and X-Translator `2607.17544`, both removed at QC on 2026-11-14).
  - `spoken-language-model`: an external speech signal consumed by an LLM, whether the paper builds
    or adapts it or feeds real audio into an existing speech LM and measures its behaviour (SKILL.md
    usage rule; AV-STE `2609.08390`, frozen Moshi behind a new front end, 2026-11-25). Do not write
    "adapted LLM only" in a prompt: it contradicts the SKILL.md rule. AR TTS-LMs consuming their
    own output do not qualify.
  - `speech-to-speech`: must fit a sub-paradigm (dialogue, S2S translation, cascade); codec-level
    audio transforms do not qualify.
  - `multilingual-tts`: the paper's own system trained or adapted across languages, **and** its
    evaluated output spans more than one language (bilingual or pooled training evaluated on each
    language, or code-switched synthesis). Adapting a model pretrained on other languages to a
    single new language does not qualify when each resulting voice is monolingual (user,
    2026-10-22: Central Kurdish `2026.lrec-1.48`, Tibetan `2605.02496`, Creole `2026.sigul-1.11`
    dropped; PS-TTS, JaiTTS and the Quechua/Spanish page kept). One LoRA adapter trained on pooled
    languages and evaluated on each qualifies (`2606.26618`); an inference-only method on a
    pretrained bilingual model does not, since it trains nothing across languages (`2606.25672`).
    Exception (user, 2026-12-16): a paper whose contribution is language coverage itself, one
    recipe applied to many languages and evaluated across them, earns it even with one monolingual
    model per language (MMS `2305.13516`: 1,107 languages, separate VITS models, 61-language
    evaluation).
  - `subjective-evaluation`: real human raters; LLM-judge or automated scoring never qualifies.
    Humans rating actual system output count even when the study exists to validate an automatic
    judge (STEB `2606.25529`); humans checking benchmark labels do not (`2605.27772`; user,
    2026-10-31). Humans rating transcripts or text responses do not count either (F-Actor
    `2026.findings-acl.242`, Self-EmoQ `2026.findings-acl.740`, 2026-11-12).
  - `disentanglement`: explicit training mechanism with ablation evidence. A separately pre-trained
    quantized stream for one factor, ablated against direct fusion, counts as such a mechanism
    (user, 2026-11-15, MeloCodec `2608.03021`: melody branch plus a timbre-under-pitch-shift test).
    So does a data-construction mechanism, such as VC-built pseudo targets that re-voice one style
    in several timbres, when it is ablated against an objective-based alternative (user, 2026-12-21,
    E3-System `2610.12993`, ablated against gradient reversal).
  - `rlhf-speech`: a paper that runs RL or preference optimization on a speech model; a reward model
    for speech dialogue earns it even without an RL loop on a dialogue policy (WavReward,
    SDiaReward; `2026.acl-long.6`, user 2026-11-12). RL on a text-only LLM does not (Self-EmoQ).
  - `self-supervised-speech`: only when the method itself uses a self-supervised speech model
    (HuBERT, WavLM, wav2vec2, w2v-BERT, data2vec-based models such as emotion2vec; user,
    2026-10-24, AffectCodec `2605.23373`), never Whisper (supervised) and never when SSL appears
    only in an evaluation metric (WavLM speaker similarity). A study whose object is SSL representations
    themselves (layer-wise probes, token leakage) earns it without any generator consuming them
    (Where Does Timbre Hide `2610.29150`, user 2026-12-24). An SSL model applied only to the
    visual stream (AV-HuBERT as a lip encoder) does not count (HoliDubber `2606.09098`; user,
    2026-10-31). A general-audio SSL encoder alone (AudioMAE, BEATs) is not a speech model and
    does not earn the slug (SemantiCodec `2405.00233`, user 2026-11-27; ALMTokenizer keeps it via
    wav2vec 2.0).
    The SSL model must be pretrained and general-purpose and supply representations the generator
    works with (input, target or token space). It does not count when it is a self-trained
    single-dataset auxiliary encoder (DriftTTS `2610.03390` MelMAE drift-loss features) or a
    speaker-verification or ASR model used only as a loss (NeuMark-Native `2610.05215`: WavLM-based
    ECAPA and wav2vec 2.0 CTC losses); a metric used as a loss is still a metric (user, 2026-12-20).
    Weight initialization from an SSL model alone does not count when the encoder is then retrained
    and no SSL representation serves as input, target or token space (BiSAT `2611.30723`, user
    2026-12-26); pretrained SSL content features feeding the generator do (CaDiS `2611.38447`, ContentVec).
  - `zero-shot-tts`: the paper's own system is evaluated on prompt-based cloning of speakers unseen
    in training. Omit it when the evaluated voices are in the training or fine-tuning data, even if
    the paper says "zero-shot" (user, 2026-10-24: Poly-SVC `2605.12310`, F5-TTS-DPS `2605.23859`),
    and when unseen status cannot be established (base model's training data unknown, targets
    from a common public corpus such as ESD; `2606.05367`, user 2026-10-31).
    The standard cloning test sets built from held-out speakers (Seed-TTS-eval, CV3-eval, MiniMax)
    count as unseen-speaker evidence unless the paper says otherwise (RSE-TTS `2611.15464` keeps the
    tag; Ruby-OPD `2611.06403`, prompts from the public JVS corpus, omits it; user, 2026-12-25).
  - `autoregressive-codec-tts`: neural-codec-token autoregression, not mel-frame AR models. For AR
    generation over continuous latents, apply it only when the paper itself trains and evaluates
    that codec or VAE as a codec (Locodec `2607.29363`, dots.tts `2606.07080`); a frozen or
    unevaluated latent space does not earn it (VocalRender `2607.27768`). No backfill of older
    pages (user, 2026-11-15).
  - A diffusion transformer trained with a flow-matching objective (VoxCPM2 LocDiT) takes
    `flow-matching`, not also `diffusion-tts` (HoliDubber, `2606.26618`; user, 2026-10-31).
  - Script-to-dialogue speech generation (two-speaker or two-channel dialogue audio rendered
    from a given script, no speech input) is `task: [TTS]`, not `SCA`; `SCA` stays for systems
    that converse (speech in, response out). ZipVoice-Dialog, DuplexGen and KABURI-TTS retagged
    (user, 2026-11-22).
- Surveys: `## Scope and Coverage` section and `tags: ["survey"]`.
- No text input (lip-to-speech, brain decoding): use `task: [TTS]` as the standing fallback and
  flag it in the verification queue; do not invent a term. Text-driven TTS with non-text
  conditioning is plain TTS.
- No task term fits (self-supervised speech models, ASR models, general ML methods, image-only
  methods): `task: []` and `architecture: []` unless a vocabulary term genuinely fits
  (`transformer-enc-dec` is FastSpeech-style seq2seq, not an encoder-only model). wav2vec 2.0,
  HuBERT and WavLM carry `self-supervised-speech` only. Image-only generative methods carry their
  architecture tag and its architecture-derived slug only (DDPM and DiT `diffusion-tts`, Flow
  Matching `flow-matching`; 2026-11-24).
- Organization when the PDF names no institution at all (no affiliation, funding or acknowledgement
  note): the rule gives "Independent Researcher". For well-known citation-discovery papers the user
  overrode this once to the known lab (HuBERT "Facebook AI", SoundStream "Google"; 2026-11-24);
  surface it in the queue, do not override silently.

Fix defects directly (or re-run the agent only when the page needs a rewrite), then re-run the
health check. Add any `review_flags` to the Manual Verification Queue; do not block the next paper
on resolving them.

## 7. Batch summary (after every 4 papers)

Post one summary, and append it to the active session doc's Session Log:

- Paper IDs, with the actual IDs checked against the numbered list.
- QC catches and fixes per paper, and any new recurring issue.
- Corpus page count and updated quarter progress numbers (from the script, not the agent).
- New `review_flags` added to the Manual Verification Queue.

Then wait for the user's go-ahead.

## 8. Interruptions

If an agent is cut off (session limit, API 5xx), inspect the **standalone content worktree**
(never `wiki/`, which can be stale) before retrying. Nothing written: retry directly. Partial
writes (page without index/log/metadata, stray figure assets): complete or reuse by hand, and
check coverage, not just structure. After a retry, also confirm `INGEST_RESULT` was emitted;
agents sometimes omit it.

Plan usage limits (verified 2026-11-28, Claude Code 2.1.316): there is no `claude usage`
subcommand and `/usage` is interactive only. Every `claude -p --output-format stream-json
--verbose` run emits a `rate_limit_event` whose `rate_limit_info.unifiedWindows` holds `five_hour`
and `seven_day` objects (`utilization` 0-1, `resetsAt` epoch seconds, `status` `allowed` /
`allowed_warning`, `surpassedThreshold`). `scripts/check_limits.py` reads it; an unattended loop
should run it before each paper and stop on exit 2. Utilization only updates between calls, so
leave headroom for one paper's worth of usage.

Scratchpad wipes (2026-12-07 and 2026-12-12, twice in one session): the session scratchpad can
be emptied mid-session. Rebuild the standing block, `mk.py` and the per-paper notes from the
transcript (the tool results and the agent subagent logs hold the full text) before the next
paper; nothing in the repos is affected.

Dropped connection between tasks (2026-12-24): when a session ends without its wrap-up, recover
from tracked state first (`git status` and `git log` in both worktrees, ahead/behind against
`origin/work/ingest` and `origin/main`, the session doc's "Resume Here"), then confirm the last
step against the previous transcript (`~/.claude/projects/<worktree path>/<session>.jsonl`, last
assistant messages). Per-paper commits and pushes mean a finished step is already on the remote;
what is usually missing is only the wrap-up (STATUS, merge, memory).

## 9. Session close

Wrap-up is a single sequence (the user may call it "wrap it up", "close out", and similar):

1. **Session doc.** Append per-batch Session Log entries; rewrite "Next Session: Resume Here"
   (progress counts, last-ingested ID, next candidates, new recurring issues, current cadence);
   update the Manual Verification Queue.
2. **`STATUS.md`.** Refresh "Last updated", the corpus-state table, the quarterly progress table
   and current priorities.
3. **This protocol.** If the session changed the procedure or confirmed a new issue class, update
   this file.
4. **Commit, push, merge, sync every repo touched**, in the order content, then infra (with the
   `wiki` submodule pointer bumped to the new content commit), then site:
   - Edit and commit from the standalone content repo, never via `wiki/` or `site/content/`
     (detached HEAD orphans the work).
   - Before merging `work/ingest` into `main`, check trunk for unpushed commits from a sibling
     stream. Expect a mechanical same-day `log.md` conflict; keep both blocks.
   - After the push, fast-forward the `work/ingest` branch back to `main` in both repos.
   - If the trunk checkout is not on `main`, use a throwaway `git worktree add /tmp/x main` for the
     submodule bump and run `git submodule update --init wiki` there first.
   - `git add -A` can stage symlinked gitignored directories; check `git status` first.
   - Commit messages describe what changed, not when; no session-number prefix.
5. **Site bump.** Ask once per session before bumping the site submodule (it triggers a live
   deploy), unless a durable instruction already covers it. If the deploy fails, start a fresh run
   ("Run workflow" on `main`) rather than re-running the failed run: a re-run uploads a second
   `github-pages` artifact to the same run and `deploy-pages` stops with "Multiple artifacts named
   github-pages" (2026-11-28). Reproduce build failures locally with `npx quartz build -o <scratch>`
   in the site repo.
6. **Memory.** Refresh auto-memory last (corpus status, any genuinely new finding). Memory is a
   convenience copy, never the source of truth; promote durable findings here or to a schema first.

## 10. Quarter close

A quarter's ingestion closes when its last accepted record is ingested and its verification queue
is empty. Before the quarter is handed to integration (user, 2026-11-22):

1. **Citation discovery refresh** for the closing quarter
   ([citation-discovery.md](citation-discovery.md#quarter-close-refresh)): rebuild the citation
   index, run `scripts/discover/citation_quarterly_top.py` for the quarter, review the candidates
   that are not in the corpus with the user, assign tiers, and onboard the approved ones
   (fetch, parse, ingest Tier 1 pages and Tier 2 stubs).
2. Record the run in `docs/records/` and the quarter's session doc, and log a `discover` line in
   `raw/pipeline_log.md`.
3. **Venue check** for the closing quarter (user, 2026-11-28). Pages ingested before the
   pre-flight proceedings check existed (added 2026-10-26), or accepted after ingest, still carry
   their arXiv date; integration freezes dates, so ingestion resolves them first. Candidates are
   every page whose canonical `published_date` falls in the quarter and whose ID is absent from all
   top-level claim YAMLs, found two ways, then unioned:
   - `scripts/audit_peer_reviewed_versions.py --wiki-dir W --output <scratch>.json`, filtered to
     entries with `frozen: false` and `current.published_date` in the quarter;
   - a direct scan of those pages' `arxiv_comment` for a venue name or acceptance wording, plus
     any proceedings record marked `is_duplicate` that points at one of them. The audit misses
     some (5 of 21 in the Q2 2026 integration handoff, e.g. "ACL 2026 Findings" with no verb, and
     ICML duplicates with no arXiv comment).

   Resolve each candidate with the section 2 rules (verify identity and the authoritative date;
   "submitted to", "-style", "extends X, accepted to Y" and templates are not acceptances), apply
   the date rule, update page frontmatter and the `papers/index.md` row, and log `review |
   re-dated` or the venue addition. Record unverifiable ones as pending in the session doc.
   Report how many pages leave the quarter. The quarter is not handed to integration until every
   candidate is resolved. **Accepted-unverified counts as resolved** (user, 2026-12-16): an acceptance
   whose proceedings are not yet on Crossref, the ACL Anthology or the venue index keeps the arXiv date
   and is listed under `deferred` in the venue-check overrides file; the quarter close does not wait
   for it. The wiki tracks the field as papers appear, so preprint dates are expected; later venues
   are added by the yearly venue sweep (`BACKLOG.md`) as a link and note, without re-dating frozen
   pages.
4. **arXiv closing re-fetch** (user, 2026-12-26): re-fetch cs.SD/eess.AS and cs.CL from the
   settled-through date in `STATUS.md` ("arXiv fetch coverage") with an explicit end date, filter
   and review what it finds, and update both dates. Rules: `docs/fetch.md`, "arXiv fetch coverage".
   If the check runs within 14 days of the quarter end, the unsettled days are rechecked by the next
   quarter's first fetch, and any find there is a late addition to this quarter.
5. Update the quarterly progress table in `STATUS.md` to mark the quarter's ingest complete.
   Check that every concept or tag candidate raised in the quarter's verification queue is listed in
   BACKLOG "Candidate Concepts and Tags" with its pages, ready for the promotion gate that opens the
   integration cycle (`docs/integration-protocol.md` §2; user, 2026-12-24).
6. **Archive the quarter's record and bootstrap the next** (user, 2026-12-16), in one commit:
   - `git mv` the root session doc (`Q{n}_{year}_INGESTION_SESSIONS.md`) to
     `docs/records/{date}-q{n}-{year}-ingestion-sessions.md` and give it an archive header
     (document type, archive date and origin, "Superseded by", and a one-paragraph summary of what the
     record holds); leave its content otherwise unchanged.
   - Create the next quarter's root doc from it: a fresh header and Goal, a Scope section (status
     counts by month by canonical `published_date`, accepted records by source with parse state, and the
     fetch-coverage gaps for that quarter), a new Resume Here, the Methodology section carried forward
     verbatim (scope precedent chain and standing notes, with quarter references updated), and an empty
     Session Log, Manual Verification Queue and the Progress snippet with the new date range. Run the
     Progress snippet once to check it.
   - Point `STATUS.md`, `BACKLOG.md` (close the quarter's item, open the next quarter's bootstrap item)
     and this protocol's "active session doc" row at the new files; `grep` for the old root path to
     catch every reference. Archived records keep their own "Superseded by" lines.
   - Commit, merge and sync as at session close (section 9). Infra only: no site bump.

Q3 2026 closed on 2026-12-16 with all five steps (record archived at
`docs/records/2026-12-16-q3-2026-ingestion-sessions.md`, Q4 bootstrapped).
Catch-up: the 2025Q3–2026Q2 refresh ran on 2026-11-22; the 2026Q3 refresh ran on 2026-12-16
(`docs/records/2026-12-16-discovery-quarterly-top100-2026Q3.md`): 7 not in the corpus, all approved
(5 Tier 1, 2 Tier 2), fetched and parsed. 2026Q4 is next, at the end of the Q4 sweep.
The step 3 venue check ran for 2026Q2 on 2026-11-29 (`docs/records/2026-11-29-q2-venue-check.yaml`):
71 flagged, 40 already resolved, 13 moved to Q3, 14 venues added, 7 not accepted, 1 user exception
(`2603.24116`, IEEE Access 2025 kept in Q2; venue recorded without `journal_date`). Record
non-acceptances as `deferred` in the overrides file so they are not re-raised.
The step 3 venue check ran for 2026Q3 on 2026-12-16 (`docs/records/2026-12-16-q3-venue-check.yaml`):
177 flagged, about 140 already resolved or not accepted, 16 migrated (14 Q3 -> Q4: 13 EMNLP 2026, 1
AACL-IJCNLP 2026 Findings; 2 re-dated within Q3: ICME, IWAENC), 19 accepted-unverified kept in Q3 (SLT,
NCMMSC, ISCSLP, APSIPA 2026, an ECCV workshop). Match the whole quarter against the cached Anthology
XML by title words plus author surnames, not only pages with an acceptance comment: 5 of the 14 had no
usable comment. Check authors as well as titles: a shared system name is not a match (DuplexGen
`2608.16053`, 2026-12-16).

---

## Recurring issue classes

Confirmed repeat offenders; keep this list current (add the date a class was last observed):

| Class | Symptom | Where it is caught |
|---|---|---|
| Index count drift | Three `wiki/index.md` counts stale or mutually inconsistent | Step 5.2 |
| Blank Org / dropped task tag | Row incomplete despite valid frontmatter | Step 5.1 |
| Full title in index row | Agent writes the untruncated title | Step 5.1 |
| Bare wikilinks | `[[id]]` in prose; agent defends it as template-mandated | Step 6 |
| Wrong abstract callout | Abstract uses the Field Significance callout type | Step 6 |
| Disallowed `[!note]` / third callout | Agent adds a `[!note]` caveat callout beside abstract and warning (2026-10-25, `2605.25504`) | Step 4 prompt (spell out the limit), `qc.py` callouts check |
| Evaluated baselines left unlinked | Systems scored in the paper's tables but absent from its reference list are linked on some pages, not others (2026-10-25, 2 of 4 in one batch) | Step 4 prompt, step 6 |
| Non-canonical `venue_type` / card label | Agent writes `technical-report` / "Technical Report" against metadata `preprint` (2026-10-25) | Step 4 prompt, step 6 |
| Task/architecture tag missing from `related_concepts` | Health check silent for architecture (2026-10-22, 2 of 4 pages; cured by an explicit per-tag coverage line in the prompt) | Step 6 |
| Concept-tag scope mistag | Tag because the paper discusses it, not performs it | Step 6 |
| Unquoted date or numeric-looking ID | Parsed as date object or float; the `generation.date` field is the usual slip (2 of 5 pages, 2026-12-19) | Step 4 prompt, step 6 (`qc.py` lists it under unquoted dates) |
| False "inconsistency" on page | Agent misreads per-group vs total or different conditions | Step 6 |
| Agent self-report contradicts file | Narrated decision differs from the written frontmatter; or the summary names an error on the page without fixing it (2026-11-30, `2606.06740`: the summary said a phoneme-purity superlative "needs narrowing" but the page was unchanged; 2026-10-25, UNISON KL ordering; 2026-11-12, VoiceStar MaskGCT bullet) | Whole of step 6; act on every defect the summary mentions |
| Batch undercount or list drift | 3 agents launched for a batch of 4, or wrong `#` range | Section 3 |
| Cleanup deferred to batch end | Slipped on 2026-10-18; led to unquoted dates and a skipped log | Section 5 |
| Padding `related_concepts` | Out-of-scope slug added to reach 3 (2026-10-21, before the scope-wins rule) | Step 6 |
| Org mismatch page vs index | `cleanup.py --org` does not sync the page; strings drift (2026-10-21, three of four papers) | Step 5.1 |
| One-sided critique of author framing | Agent cites only the comparisons that go against the authors (2026-10-21) | Step 6; ask for the full comparison in the prompt |
| Docling table numbering | `assets/table-N` does not follow the paper's numbering; labels swapped or garbled; row labels split or lost; values shifted one column or packed several per cell (2026-11-11, three of eight papers; 2026-11-12, garbled tables in most ACL papers, one table missing a whole row) | Step 4 prompt (resolve via `pypdfium2` on the PDF), step 6 |
| Separator swapped to avoid em dashes | Agent writes `- [[id|Name]]: ...` in Wiki Connections (2026-10-22) | Step 4 prompt (spell out the template), step 6 |
| Unquoted numeric `related_papers` | `[2010.05646, ...]` parses as floats (2026-10-22) | Step 4 prompt, `qc.py` unquoted check |
| Dated log section appended at end of `raw/pipeline_log.md` | File is newest-first; 2026-10-23 section landed at the bottom (moved 2026-10-24) | Section 9 |
| Derived-metric sign reversed | Page defines a gap as "speech minus text" while the table is text minus speech (2026-10-23) | Step 4 prompt, step 6 (check against the table) |
| Stale "proceedings not yet published" note | Session doc said Interspeech 2026 was not on ISCA a month after it was; 51 Q2 records were in fact Q3 (2026-10-26); EMNLP 2026 (October 24-29) was still on the pending list on 2026-12-01 though on the ACL Anthology, moving DuraS2ST `2609.33742` and at least 18 ingested Q2/Q3 pages to Q4 (`BACKLOG.md`) | Section 2, proceedings check |
| Standing prompt drops a protocol exception | Hand-written per-paper prompt omitted the `spoken-language-model` benchmark exception, so the agent excluded it (2026-10-26, COMPASS); a rewritten block contradicted the SKILL.md type table and another omitted the scope stop rule, so an environmental-sound-only codec page was written (2026-11-13, `2604.17852`, `2607.01865`) | Step 4: one standing block copied verbatim; step 6 |
| Page written despite scope stop | Agent ingests a no-generation paper citing a precedent instead of flagging (2026-10-31, `2606.14004`; 2026-11-25, SpeechAnnotator `2609.09947`, which also claimed the metadata accept cited a precedent it does not, and ProPS `2607.05276`) | Step 4 prompt, step 6; queue the scope call, the user decides |
| "Check the PDF" note on page | Agent leaves a reader-facing note about a garbled parse instead of resolving it (2026-10-31, STEB) | Step 4 prompt, step 6 |
| Speculative product-to-model link | A commercial API linked to a research page of the same brand (2026-10-31, MiMo; 2026-11-15, "FishAudio S2" table label linked to the Fish Audio S2 report while the reference is a 2024 commercial system) | Step 4 prompt, step 6 |
| Page-1 notice missing from the parse | Pre-flight grepped `paper.md` and missed a PMLR camera-ready footnote that Docling dropped (2026-11-15, `2606.12940`) | Section 2 (read page 1 of the PDF) |
| Health check on the stale submodule | `health_check.py` without `--wiki-dir` checks `wiki/` and silently skips the new pages (2026-11-15); `SPEECH_WIKI_CONTENT_DIR` does not change that default (2026-12-01: 1,251 pages checked instead of 1,334) | Step 6 (always pass `--wiki-dir`) |
| Non-slug field trimmed with a capped slug | Agent drops `conditioning: multilingual` together with the `multilingual-tts` slug at the 6-slot cap (2026-11-21, CuteTTS) | Step 4 prompt (non-slug fields are never trimmed), step 6 |
| Evidence concept dropped at the cap | Agent drops `subjective-evaluation` to fit 6 slugs although nothing inherited is tagged (2026-11-15, Luna-TTS; user kept the agent's choice) | Step 6 |
| Quoted list fields | Agent writes `task: ["TTS"]` and quoted `architecture`/`type` lists; health check and `qc.py` silent (2026-11-11, `2606.07240`) | Step 4 prompt, step 6 (read the frontmatter) |
| Camera-ready prose quotes preprint numbers | Proceedings table updated but the results prose still quotes the preprint's numbers (2026-11-11, `2604.26136`: fine-tuning results changed sign for French) | Section 2 source version; step 6 (check prose numbers against the primary table) |
| Unvalidated metric tagged `evaluation-metrics` | Agent tags the concept for a newly proposed metric never checked against human judgment (2026-11-13, GRAFT D-PER; 2026-11-22, phrase-localized LCG `2609.01016`, restored by the user as a one-off) | Step 6 (proposes AND validates) |
| Inference stated as fact | Agent writes its own reading of an unstated procedure as a finding (2026-11-12, `2026.findings-acl.940`: test descriptions "derived from the target audio") | Step 4 prompt (hedge or omit), step 6 |
| Template opening rewritten | Agent replaces the Field Significance `Moderate — ` opening to avoid an em dash (2026-11-12, `2026.findings-acl.199`) | Step 4 prompt, step 6 |
| Agent claims a clean parse | Agent reports "Docling parsed every table cleanly" while the tables are missing from `paper.md` (2026-11-24, Diff-VC); values were right only because it read the PDF | Step 6 (check metric values against the PDF text, not the parse) |
| `qc.py` callout false positive on stubs | `[!info]` Citation Stub banner reported as disallowed (2026-11-24, all 10 stubs) | Section 3 (ignore for Tier 2) |
| Logo-only affiliation missed | No text affiliation on page 1, so the agent fell back on release links; the institutions were header logos (2026-11-25, AuK `2609.08936`) | Step 4 prompt (render page 1), step 6 |
| `qc.py` adoption-language false positive | "dominant" in a non-adoption sense ("dominant directions", "Chinese-dominant", "dominant risk") is flagged (2026-11-25, three pages) | Step 6 (read the line; no fix needed) |
| Unevaluated component given its concept slug | `neural-codec` tagged for a tokenizer the page itself says has no reconstruction metrics (2026-11-25, StepAudio 3 Gen); `flow-matching` for a training-only regularizer (UniStream, removed at the queue) | Step 6 (evaluated-evidence rule) |
| Over-broad "best" claims | "Best MCD" true only among a subset of rows; stronger rows elsewhere in the same table (2026-10-23; three more on 2026-10-24, incl. "best" on a tie; 2026-11-30, VoCodec `2606.05892` "best unvoiced LSD" for a variant beaten by a baseline) | Step 4 prompt: agents list every superlative with its supporting cells; step 6, read the whole table |
| Right number, wrong cell | A value quoted from the neighbouring column of the same table (FreeVC FAD to the source given as FAD to the target, kNN-FM-VC `2609.27230`, 2026-11-30; a baseline minimum read from the wrong heatmap cell, 2.24 for 2.11, Lombard TTS `2606.23176`, 2026-12-01, which the agent flagged itself); the PDF decimal check passes because the number exists | Step 6 (re-read every comparison against its column, not only the number check) |
| Figure left after a type change | `field_significance.type` moved off `architectural-novelty` at the queue but the architecture figure stayed (RePlay `2609.31588`, 2026-11-30, removed with the change) | Queue resolution: drop the figure and its asset folder whenever the type loses `architectural-novelty` |
| Prompt notes wrong about the paper | Main-session notes misread a table rank (S5-TTS `2606.21882`: "SSIM lowest but one", actually third; 2026-12-01); the agent checked the PDF and corrected it in its report | Step 4 prompt (state ranks only after checking every row), step 6 (read the agent's corrections) |
| Same-name dataset, different paper | A dataset cited through a different paper from the corpus page of that name (ESD: EmoInstruct-TTS `2606.20650` cites the ICASSP 2021 VC paper, the corpus page `2105.14762` is the Speech Communication paper; 2026-12-01. 2026-12-02: corpus "MELD" `2605.29859` is a mel-spectrogram speech LM, not the MELD emotion dataset; `icassp-2010-stoi` is not the TASLP 2011 STOI paper most papers cite; `icassp-2001-pesq` is not the ITU-T P.862 standard) | Step 6 (match the reference title, not the dataset name) |
| Docling drops a minus sign | A negative credible-interval bound parsed without its sign looked like a "reversed CrI" in the main-session notes (2026-12-12, `interspeech-2026-0747`); the agent checked the PDF | Step 4 prompt (check signs in the PDF before calling an interval inconsistent), step 6 |
| Paper states a figure inconsistently | One quantity given three ways across sections (speedup 4.7x, 8.7x, 8-fold; text p = 0.960 vs figure 0.937, `interspeech-2026-0887`, 2026-12-12) | Step 6: report the measured cells, state the inconsistency neutrally |
| Agent misstates an interval overlap or ranking on its own page | "only just fail to overlap" for SMOS intervals that do overlap (MinFlow-SVC `interspeech-2026-2090`); "lowest MAS after step 0" where step 1,000 is lower (`interspeech-2026-1579`; the agent caught it in its report); 2026-12-13; recurred 2026-12-14: "CIs overlap every baseline" where IMOS against FireRedTTS3 does not (`2609.36287`), "clearly stronger" for overlapping intervals (`2609.32777`), "well within" for a narrow overlap (`interspeech-2026-3079`) | Step 6: recompute every interval and ranking sentence from the cells, even when the superlative list looks consistent |
| Pre-flight note wrong about the group or test set | "same group" for an unrelated lab (`interspeech-2026-2150` RIKEN vs the Taiwanese ELVC papers); M4Singer named as the test set when evaluation is OpenSinger zero-shot (`interspeech-2026-2090`); 2026-12-13 | Check affiliations and §Experiments before writing group or test-set claims into notes; agents verify against the PDF |
| Long agent runs eat the usage window | single agents ran 60-80 minutes (`interspeech-2026-1596`, `-2018`) and took 15-16 points of the 5-hour window each, against about 4-5 for a normal paper (2026-12-13) | Check `check_limits.py` after every paper (user); leave headroom for one long run |
| Agent reads values off a plot with no printed numbers | a "median around 80" from a box plot (IN-F5 `interspeech-2026-3366`, 2026-12-14), against the rule that figure values are quoted only when printed | Step 6: check every number numchk cannot find in the PDF text; remove plot readings or replace them with the paper's own wording |
| Pre-flight notes name invalid vocabulary | main-session notes suggested `field_significance.type` values that do not exist (empirical-study, resource, system-demo; 2026-12-14), caught before launch | Section 4: take type suggestions only from the SKILL.md table quoted in the standing block |

## Known discrepancies to resolve

- `ingest-agent/SKILL.md` and `content.md` still describe the agent updating `papers/index.md`,
  `wiki/index.md`, `log.md` and metadata itself. Under Mitigation B (current practice) the main
  session does this. Either narrow the SKILL.md for the default case or keep stating the override
  in every agent prompt (section 4).
- Older session docs (`docs/records/`) and the Q3/Q4 integration docs may still carry their own
  copy of ingest methodology; this file is canonical.
