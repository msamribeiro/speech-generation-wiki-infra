# Backlog

## Ingest [P0 · active]

Resume the corpus frontier with Q3 2026 now that the Q2 ingest and Q4 integration cycles are closed.

Status snapshot 2026-09-27 (by `published_date`; accepted = accepted + ingested; a dedup pointer such as `iclr-2026-kYkfCs4ZAH` is not counted). Accepted / downloaded / parsed / ingested: **Q1** 171 / 171 / 171 / 171 (closed, see below — the 9 stragglers are now ingested); **Q2** 245 / 245 / 245 / 4 (241 awaiting ingest, all downloaded and parsed); **Q3, partial** 114 / 2 / 2 / 0. Across 2026, 355 accepted papers await ingest, 353 of them parsed and ready. Review and pending are 0 everywhere.

- [x] Run dedup pass on 56 OpenReview papers (ICLR 2025: 13, NeurIPS 2025: 16, ICLR 2026: 27) — 8 collisions found (all ingested arXiv copies); arXiv records marked `is_duplicate`, proceedings records marked `ingested` with `wiki_page_id` pointers *(completed 2026-06-29)*
- [x] Pre-Q3 batch — 16 papers (NAACL 2025, ICLR 2025, workshop venues: COLING, CHiPSAL, ComputEL, NoDaLiDa) ingested 2026-06-29; corpus at 354 pages *(completed 2026-06-29)*
- [x] Ingest 2 deferred ICLR 2025 papers: `iclr-2025-hQvX9MBowC` (DiTTo-TTS), `iclr-2025-uxDFlPGRLX` (FlowDec) *(completed 2026-06-30)*
- [x] Continue chronological ingest of remaining accepted papers through end of Q3 2025 — COMPLETE 2026-07-17 (session 13): 364 ingested, 0 remaining, 107 rejected, 471 total in scope; corpus reached 592 pages, 0 errors corpus-wide throughout; full session log archived at `docs/records/2026-07-17-q3-2025-ingestion-sessions.md` *(completed 2026-07-17)*
- [x] Continue chronological ingest of Q4 2025 (October–December) accepted papers — COMPLETE 2026-08-02 (session 20): 180 ingested, 0 remaining, 67 rejected, 247 total in scope (includes `2510.12116`, resolved rejected 2026-08-02 after being left pending since session 15); corpus reached 745 pages, 0 errors corpus-wide throughout; full session log archived at `docs/records/2026-08-02-q4-2025-ingestion-sessions.md` *(completed 2026-08-02)*
- [x] Continue chronological ingest of Q1 2026 (January–March) accepted papers — COMPLETE 2026-08-22: 162 ingested, 0 remaining, 62 rejected, 224 total in scope; corpus reached 900 pages, 0 errors corpus-wide throughout; full session log archived at `docs/records/2026-08-22-q1-2026-ingestion-sessions.md` *(completed 2026-08-22)*
- [x] Continue chronological ingest of Q2 2026 (April–June) accepted papers — COMPLETE 2026-10-31: 160 ingested in ten rounds, 62 rejected; two retitled Interspeech 2026 pages (`2603.05373`, `2604.16211`) moved to Q3 on 2026-11-01, leaving 158; 2 accepted papers held for the peer-reviewed-version rule (`2606.12940` ICML 2026, `2606.13006` IJCAI 2026), which moves them to Q3. Corpus at 1,061 pages, 0 errors. Operating record archived at `docs/records/2026-11-01-q2-2026-ingestion-sessions.md` *(completed 2026-10-31)*
- [x] Q1 2026 stragglers — 9 accepted ACL Anthology workshop papers added by the 2026-08-23 ACL 2026 fetch, after Q1 was closed out on 2026-08-22: 5 IWSDS 2026 (`2026.iwsds-1.3/4/9/10/16`) and 4 March workshop papers (`2026.abjadnlp-1.6`, `2026.africanlp-main.23`, `2026.eacl-short.16`, `2026.loreslm-1.54`). Downloaded, parsed, and ingested 2026-09-27 in three small batches (4/4/1); corpus reached 909 pages, 0 net errors after fixing a couple of bare-wikilink warnings caught by the per-paper health check. One manual field_significance judgment call on `2026.iwsds-1.16` (moderate vs. low) reviewed and downgraded to low. Q1 2026 is now fully closed: 171 accepted, 171 ingested, 0 remaining. *(completed 2026-09-27)*
- [x] Q3 2026 (July–September) — COMPLETE 2026-12-16: sweep closed 2026-12-14 (395 pages), quarter close 2026-12-16 (venue check moved 14 to Q4; 2026Q3 citation discovery, 7 pages); record archived at `docs/records/2026-12-16-q3-2026-ingestion-sessions.md`. Earlier history: operating record created 2026-11-01. Done: Interspeech 2026 ISCA fetch with dedup (2026-11-01: 203 records, 109 duplicates kept non-canonical, 70 new accepted with PDFs downloaded). Done 2026-11-07: arXiv top-up through 2026-09-30 with dedup (13 arXiv preprints of ISCA records, ISCA canonical), filter and review; all 224 missing PDFs downloaded; parse batches 1-3 of 7. As of 2026-11-07: 34 ingested, 364 accepted (204 parsed, 160 with PDFs awaiting parse incl. the 70 ISCA), 229 rejected. Remaining pre-flight: parse batches 4-7; the peer-reviewed-version rule below. ICASSP, ASRU and SLT still have no fetcher (see Infrastructure)
- [ ] Bootstrap Q4 2026 (October–December) — operating record `Q4_2026_INGESTION_SESSIONS.md` created 2026-12-16 (24 accepted, 23 parsed; 14 ingested via the Q3 venue check). Fetch window locked to 2026-12-15 (user, 2026-12-17; the rest of December at the quarter close). EMNLP and IJCNLP-AACL 2026 fetched 2026-12-17 (63 pending filter). To do: filter those; arXiv top-up 2026-10-01 to 2026-12-15 (cs.SD/eess.AS and cs.CL) with dedup, filter and review; re-parse DuraS2ST `2609.33742`; downloads and parse; then the chronological sweep.
- [ ] **Fetch ISCA workshop proceedings (found 2026-11-01)** — only Interspeech has ever been fetched from the ISCA archive; a 2026-11-01 survey of its event list (keyword title filter, then title-matched against the corpus) found these worth fetching: **SSW 2025** (13th Speech Synthesis Workshop, 24-27 Aug 2025: 39 papers, 27 pass the title filter, 19 not in the corpus, 8 already ingested from arXiv), **Blizzard Challenge 2025** (3 TTS system descriptions), **SPSC 2025** (2 candidates, likely 1 accept: an anti-cloning watermark); and, smaller, **Speech Prosody 2026** (26-29 May 2026, Q2: 28 new title hits but only about 5 likely in scope, e.g. TTS question-prosody evaluation, prosodic segmentation for synthesis, two codec prosody probes; the rest is linguistics, out under the 2026-11-01 curiosity-paper rule), **Odyssey 2026** (June 2026, Q2: 1 likely, VC emotion-preservation metrics), **JEP 2026** (June 2026, Q2: 1, formant indicators for TTS quality), **AVSP 2026** (2 Oct 2026, Q4 2026: 1, color-based emotion synthesis). Not useful: CHiME, WOCHAT, MLC-SLM and the Doctoral Consortium 2026. Work: (1) generalise `scripts/fetch/isca.py` beyond Interspeech: it hardcodes the `interspeech_{year}` URL, the `_interspeech.html` link pattern and the `Interspeech.{year}` DOI pattern; add an event option with per-event conference dates (verify each from the event index page) and non-Interspeech `venue` values (`workshop` or `other`, see docs/schemas/metadata.md); (2) fetch, filter and dedup each event against the whole corpus as for Interspeech 2026 (existing record canonical, `source_ids.isca`/`doi` added); (3) **decide with the user first** how to handle SSW/Blizzard/SPSC 2025: they fall in Q3 2025, which is integrated, snapshotted and reported, so new papers would be late additions needing a bounded corrective integration (the Q4 stragglers precedent) while the frozen snapshot stays as published; Speech Prosody/Odyssey/JEP 2026 land in Q2 2026, which is not integrated, so they can be ingested as Q2 additions. Related: the ingested page `2603.14035` (dated Q1 2026) is a Speech Prosody 2026 paper and moves to Q2 under the peer-reviewed-version rule below; add it to that backfill.
- [ ] **Peer-reviewed versions after ingest (user decision 2026-10-26)** — claim membership is the sole freeze authority; frozen records retain the summarized-version venue and canonical date while recording the later publication separately. The deterministic migration, schema, health behavior, and Q1 execution batch are implemented on `work/peer-reviewed-versions`; see `docs/records/2026-11-08-peer-reviewed-version-migration.md`. **Q1 batch complete 2026-11-08:** 20 verified records updated; 16 moved Q1→Q2, ASRU moved to Q4 2025, SLT moved to Q4 2024, and two AAAI papers stayed in Q1. `2603.19831` was excluded as explicitly non-archival; `2603.24144` remains deferred pending an authoritative ICME proceedings record. Remaining corpus-wide work: verified Interspeech/ICML/ACL and other venue batches, including frozen historical records. Do not duplicate this work in ingestion or integration branches. **Since 2026-11-11 (user decision)** records not yet ingested are switched to their known peer-reviewed version at ingest time (`docs/schemas/metadata.md`, "Source Version at Ingest"; `scripts/ingest/use_peer_reviewed.py`), so the batches only cover pages already written from a preprint (link and note, no re-ingest) and records whose peer-reviewed version appears later.
- [ ] **EMNLP 2026 proceedings published: fetch, re-date, onboard (found 2026-12-01; do before the Q2 integration manifest is frozen)** — EMNLP 2026 (Budapest, **October 24–29, 2026**, so Q4 2026) is on the ACL Anthology (main 2,704, Findings 2,478, industry 266, demos 86 papers), and the corpus has no EMNLP 2026 fetch (0 records). The only EMNLP 2026 handling so far is the pending-acceptance sentence on preprint pages. A 2026-12-01 title match of the anthology index against the corpus (exact or ≥0.85 similarity; retitled versions slip past it, so every count below is a minimum: 2 of 8 spot-checked titles were retitles) found:
  - **Ingested Q3 2026 pages that leave Q3 for Q4** (in no claim YAML, so re-dated under the date rule; pages keep the preprint content and gain `url_peer_reviewed` plus the italic note, no re-ingest; their "accepted to EMNLP 2026; this page summarizes the arXiv preprint" sentence becomes stale): main/industry `2606.10581` ParaBridge (`2026.emnlp-main.235`), `2609.01246` Ready to Speak (`.248`), `2608.23791` EmoTra-TTS (`.736`), `2607.19810` SimulS2ST-Omni (`.1135`), `2608.28970` Diagnose-Then-Refine (`.1229`), `2605.29948` HoliTok (`.1308`), `2609.01016` Phrase-Localized LCG (`.1325`), `2609.08390` AV-STE (`.1486`), `2609.10765` French full-duplex benchmark (`2026.emnlp-industry.137`); Findings `2609.23729` TTS-Guard (`2026.findings-emnlp.236`), `2606.02739` EntangleCodec (`.851`), `2608.27848` cross-lingual prosody (`.1253`); retitle found by hand `2606.31247` FlexiSLM (`2026.emnlp-main.497`). **Done 2026-12-16** by the Q3 quarter-close venue check (`docs/records/2026-12-16-q3-venue-check.yaml`): these 13 plus TokenMapper `2609.12563` (AACL-IJCNLP 2026 Findings) re-dated to Q4, stale sentences removed. Correction: `2608.16053` DuplexGen is not `2026.emnlp-main.2618` (different title and authors) and stays in Q3.
  - **Ingested Q2 2026 pages that leave Q2 for Q4** (in no claim YAML; **must be re-dated before the Q2 manifest is frozen**, otherwise they enter Q2 claim YAMLs with the wrong date and freeze there): `2604.16287` NaijaS2ST (`2026.emnlp-main.665`), `2605.29859` MELD (`.1584`), `2605.27984` KVoiceBench (`2026.findings-emnlp.1878`), `2606.03241` S2ST benchmarking (`.2194`).
  - **Frozen earlier pages** (in claim YAMLs; venue link and italic note only, dates unchanged): `2603.16783` SpokenUS, `2603.23938` OmniACBench, `2601.19952` LTS-VoiceAgent, `2508.02013` SpeechRole, `2510.10774` ParsVoice, `2510.22588` UltraVoice, `2512.04720` M3-TTS.
  - **Accepted, not yet ingested:** `2609.33742` DuraS2ST (`2026.emnlp-main.1525`, 10/10 authors) switched to the ACL version and re-dated Q3 → Q4 at the 2026-12-01 pre-flight; `2608.09930` (`2026.emnlp-main.1857`) is already dated Q4.
  - **Not in the corpus:** about 165 EMNLP 2026 titles with speech/audio keywords; most are ASR, hate-speech or audio-understanding work, roughly 25-30 look in scope (e.g. TTS-Hub, TTS2 test-time scaling, Findings SEAM, BiMTokenizer, LoSATok, StreamAlign, SpeechEditBench, FlexLTS lip-to-speech, the sparse emotion-control circuit in LLM-TTS, multi-neighbor token prediction for codec LMs, S2M-Inject, AP-GRPO, full-duplex interactivity alignment and Model Interruption Bench, MENASpeechBank, Voice of Australian-AI), some of them likely retitled versions of corpus records. They land in Q4 2026.

  **Progress 2026-12-17:** steps (1) to (4) done for EMNLP 2026 and IJCNLP-AACL 2026 (`acl.py --events`, co-located workshops included): 69 new records (39 of them hand-triaged keyword misses), 6 duplicates rejected after the author screen (FlexiSLM, HoliTok, `.1857`, the retitled full-duplex survey `2606.19453`, M3-TTS, TTSR), 14 frozen pages linked with dates unchanged (the four Q2 pages above were frozen by the Q2 integration before this ran, so they keep their Q2 dates). Remaining: step (5), filter the 63 pending records, download and parse. Step (6) is moot (Q2 integration closed).

  Work: (1) add `("EMNLP", 2026): {"date": "2026-10-24", "month": 10}` to the hardcoded date table in `scripts/fetch/acl.py` (it stops at 2025; the known fetcher date-table gap) and check how Findings and industry/demo volumes are dated; (2) fetch EMNLP 2026 main, Findings, industry and demos; (3) dedup against the whole corpus with the author screen for retitles (existing arXiv record canonical; the ACL record `is_duplicate`), which also yields the complete list of affected pages; (4) re-date the unfrozen pages (Q2 and Q3 above, plus any found by the author screen) with a reviewed overrides YAML in `docs/records/` through `scripts/migrate_peer_reviewed_versions.py` (dry run, then `--apply`; move its appended log lines into the dated section), update page frontmatter, card, `papers/index.md` rows and the stale pending-acceptance sentences; add links and notes to the frozen pages; (5) filter the new records, download and parse the accepted ones into the Q4 2026 queue; (6) tell the Q2 integration stream to regenerate its manifest after step 4. The lists above came from the anthology event page (`aclanthology.org/events/emnlp-2026/`) and the Findings volume page; step 3 supersedes them.
- [ ] **Yearly peer-reviewed venue sweep (user decision 2026-12-16)** — the wiki ingests and integrates papers as they appear, so most pages are frozen with their preprint date before the paper reaches a venue; quarter closes no longer wait for unverifiable acceptances (protocol section 10). Once a year: fetch the year's proceedings and journals (Interspeech, ICASSP, ACL family, SLT/ASRU, NeurIPS/ICLR/ICML, TASLP and other main journals), match them against the whole corpus by title words plus author surnames, and run `audit_peer_reviewed_versions.py` / `migrate_peer_reviewed_versions.py` with a reviewed overrides file: frozen pages gain the venue link and italic note with dates unchanged (snapshots and reports stay reproducible); unfrozen pages follow the date rule; stale "the authors state that the paper is accepted to X" sentences are replaced. First candidates: the 19 accepted-unverified Q3 2026 pages in `docs/records/2026-12-16-q3-venue-check.yaml` (SLT, NCMMSC, ISCSLP, APSIPA 2026, ECCV ABAW workshop). Open question for later: whether to drop the conference-date rule for new papers and keep the first public (arXiv) date throughout.
- [ ] **Citation-discovery 2026Q3 refresh (2026-12-16)** — 7 papers not in the corpus, user approved all with the suggested tiers: Tier 1 Glow-TTS `2005.11129`, InstructTTS `2301.13662`, MMS `2305.13516`, kNN-VC `2305.18975`, StyleTTS 2 `2306.07691`; Tier 2 SUPERB `2105.01051`, DNSMOS P.835 `2110.01763`. Fetched, downloaded and parsed. **Ingested 2026-12-16** (CD-10: 5 Tier 1 pages after the peer-reviewed-version pre-flight, 5 switched to NeurIPS/ISCA/JMLR PDFs, InstructTTS and DNSMOS P.835 kept as arXiv text with venue links; CD-11: 2 Tier 2 stubs). Remaining: all date from 2020-2024, before the integrated Q3 2025 cut-off, so they join the catch-up integration with the 2025Q3–2026Q2 discovery pages. Record: `docs/records/2026-12-16-discovery-quarterly-top100-2026Q3.md`, manifest `docs/records/2026-12-16-discovery-fetch-manifest.md`.
- [x] **arXiv recheck of 2026-08-10 to 2026-08-19 (found 2026-12-26)** — done 2026-12-26 (both sources): 2 new records, SceneTTS-Bench `2609.26255` (submitted 2026-08-13, announced in September; accepted, a Q3 2026 late addition, entry below) and TTS-Q `2610.12474` (v1 2026-08-11, fetched v3 dated 2026-10-20, so Q4). *(completed 2026-12-26)*
- [ ] **Late additions to closed quarters from the Q4 2026 fetch (user decision 2026-12-18)** — accepted records whose canonical date falls in an already closed or integrated quarter: they are re-dated under the date rule, ingested in the Q4 sweep as usual (pages carry their real date), and integrated later through the historical corrective queue (the one sequenced after Q3 publication in `docs/records/2026-12-16-q3-2026-integration-sessions.md`); published snapshots and reports stay unchanged. Papers: `2610.00063` (arXiv 2026-09-04, Q3 2026; submitted in September, announced in October), `2609.26255` SceneTTS-Bench (arXiv 2026-08-13, Q3 2026; found by the 2026-12-26 arXiv recheck; Q3 integration was already under way, so it joins a later reintegration pass), `2612.28076` Text Judges Can't Hear (arXiv 2026-08-27, Q3 2026; harvested by the 2026-12-26 cs.CL top-up, which selects by OAI datestamp; its "Accepted at NLPCC 2026" comment is not verifiable on Crossref, so it keeps the arXiv date, NCMMSC precedent; later reintegration pass), `2610.06057` (SPECOM 2026, 2026-09-19, Q3 2026), `2611.32795` (Speech Prosody 2026, 2026-05-26, Q2 2026), `2507.02115` (SSW 13, 2025-08-24, Q3 2025; first posted 2025-07-02). Record: `docs/records/2026-12-18-q4-preflight-redating.yaml`. Two mechanisms produce these every quarter (preprints posted after their venue; fetch dates that differ from the canonical date), so expect a few per quarter and add them here.
- [ ] **Q4 2025 late additions: catch-up integration (user decision 2026-11-11)** — two ASRU 2025 papers belong in Q4 2025 (conference date 2025-12-06) after Q4 was integrated, snapshotted and reported: `2506.04518` (ingested; moved Q1 2026 → Q4 2025 by the 2026-11-08 Q1 peer-reviewed batch; in no claim YAML) and `2607.19859` StellarTTS (accepted and parsed; fetched with the Q3 2026 arXiv batch, first posted 2026-07-22; verified 2026-11-11 via Crossref, DOI 10.1109/asru65441.2025.11434642, 9/9 authors). StellarTTS was re-dated to ASRU 2025 (2025-12-06) and ingested as a Q4 2025 page on 2026-11-15 (preprint source; IEEE PDF not retrievable by script). Later, run one bounded corrective Q4 integration covering both (the PACC `2605.18001`/`2605.25504` precedent); the published Q4 snapshot and report stay unchanged.
- [ ] **Citation-discovery catch-up, 2025Q3–2026Q2 refresh (2026-11-22)** — `scripts/discover/citation_quarterly_top.py` found 40 highly cited papers not in the corpus (the June run missed title-only citations); user approved all 40 (24 Tier 1 incl. WavLM, HuBERT, wav2vec 2.0; 16 Tier 2). Metadata written (34 arXiv via `citation_discovery_fetch.py`, 6 hand-built), 36 PDFs downloaded and parsed. Progress 2026-11-24: 25 ingested (15 Tier 1, 10 Tier 2) after applying each paper's peer-reviewed venue and date (protocol section 2). To do: ingest the remaining 8 Tier 1 pages and 3 Tier 2 stubs (venue check first), interleaved with the Q3 sweep by session (the user picks the stream at session start; sessions are not mixed); the new pages date from 2014 to 2023, before the integrated Q3 2025 cut-off, so they need a catch-up integration pass like StellarTTS; get PDFs by hand for `icassp-2001-pesq`, `icassp-2010-stoi` (IEEE), and source text for `cstr-vctk-2019` and `keithito-ljspeech-2017` (dataset pages, no paper); `citation_discovery_fetch.py` generalized 2026-12-16 (quarters from the manifest header, `--tier`/`--role`). Record: `docs/records/2026-11-22-discovery-quarterly-top100-2025Q3-2026Q2.md`; procedure: `docs/citation-discovery.md`, protocol section 10

## Content Stage Implementation [P0 · in-progress]

- [x] **Q2 2026 integration** — Completed all 573 memberships across 23 concepts, finalized all
  5,629 reconciliation candidates, published the immutable Q2 snapshot, refreshed all concept
  pages and the field overview, and generated the Q2 quarterly report. See
  [the Q2 integration session record](docs/records/2026-11-28-q2-2026-integration-sessions.md).
  *(completed, merged, and deployed 2026-12-16)*
- [ ] **Review MaskGCT's concept membership (integration; found 2026-12-13; deferred beyond Q2)** — MaskGCT
  `2409.00750` is fully non-autoregressive (masked generative transformers), but its page carried
  `architecture: [autoregressive-LM]` and still lists `autoregressive-codec-tts` in
  `related_concepts`; its evidence sits in `_claims/autoregressive-codec-tts.yaml` (also
  emotion-synthesis and multilingual-tts). On 2026-12-13 (user) the page architecture and its
  `papers/index.md` row were corrected to `diffusion` (as for ElasticDLM `interspeech-2026-1069`
  and LLaDA-TTS `2603.26364`); the concept tags and claim YAMLs were left alone. At the next
  This is not part of the closed Q2 snapshot. At the next corrective or Q3 integration pass,
  decide whether MaskGCT's claims belong under autoregressive-codec-tts (they may
  serve there only as a non-autoregressive contrast) or under diffusion-tts, then align the page's
  `related_concepts`.
- [ ] **LLaMA-Omni2 has two pages (found 2026-12-26, needs a user decision)** — `2025.acl-long.912` (ACL, ingested 2026-05-29, in 6 claim YAMLs) and `2505.02625` (arXiv, ingested 2026-06-16, in 5 claim YAMLs) are the same paper, both `status: ingested`, neither flagged `is_duplicate`. Found when the Basque speech-LM page `2610.36911` linked the arXiv ID. Both IDs are in claim YAMLs, so the 2026-11-29 merge procedure applies (keep the first-ingested page, `2025.acl-long.912`; delete the other page and index row, keep its record `ingested` with `is_duplicate`/`canonical_id`/`wiki_page_id`; repoint `related_papers`; integration folds the evidence). Not done mid-ingestion; decide with the user.
- [ ] **Merge the duplicate speech-LM survey evidence (integration; deferred beyond Q2)** — "Recent Advances in Speech
  Language Models: A Survey" (Cui et al.) had two pages; on 2026-11-29 (user) the arXiv page
  `2410.03751` was removed and the ACL page `2025.acl-long.682` kept as canonical. `2410.03751`
  is now a dedup pointer (`wiki_page_id`/`canonical_id` -> `2025.acl-long.682`, status kept
  `ingested`). Both IDs still carry evidence: `2410.03751` in autoregressive-codec-tts,
  evaluation-metrics, neural-codec, self-supervised-speech, spoken-language-model and
  speech-to-speech; `2025.acl-long.682` in autoregressive-codec-tts, evaluation-metrics,
  neural-codec, rlhf-speech, self-supervised-speech and spoken-language-model. Fold the
  `2410.03751` entries into `2025.acl-long.682` (dedupe overlapping claims; note the canonical
  date is 2025-07-27, Q3 2025), leave the immutable snapshots as they are, and decide whether the
  registry needs a note. Ingest side is done; this item is integration-owned but does not reopen
  the immutable Q2 snapshot or report. Handle it in the next corrective or Q3 integration pass.

Execute the redesigned three-stage pipeline in the wiki content repo. Integration agent spec and schema are complete (2026-06-24); design doc at `docs/design/integration-agent.md`. `_claims/` directory exists; `concepts/_evidence/` removed. YAML validation is covered by the Pipeline Health Suite integrate module (`scripts/checks/integrate.py`, built 2026-07-15).

- [x] Run integration passes for all supported concepts — per-concept, two-phase model. Dedicated session note archived at `docs/records/2026-08-02-q3-2025-integration-sessions.md` (scope: all papers published before Q4 2025, across all 23 concepts). **`flow-matching`, `speech-to-speech`, `rlhf-speech`, `evaluation-metrics`, `disentanglement`, `autoregressive-codec-tts`, `instruction-conditioned-tts`, `prosody-control`, `zero-shot-tts`, `diffusion-tts`, `subjective-evaluation`, `spoken-language-model`, `neural-codec`, `voice-conversion`, `self-supervised-speech`, `speaker-adaptation`, `multilingual-tts`, `emotion-synthesis`, `gan-vocoder`, `streaming-tts`, `transformer-enc-dec-tts`, `singing`, and `fine-tuning` are fully closed** (Phase 1 + Phase 2): 97/97, 60/63, 29/29, 285/286, 100/100, 165/165, 44/44, 94/94, 203/203, 46/46, 180/180, 127/127, 183/183, 87/87, 146/146, 79/79, 75/75, 73/73, 60/60, 54/54, 28/28, 10/10, and 1/1 Q3-scoped papers respectively (the 3-paper gap on speech-to-speech and the 1-paper gap on evaluation-metrics are intentional exclusions). `multilingual-tts` closed on 2026-07-29 after four Phase 1 batches and one Phase 2 synthesis pass, with 7 method_families and 17 claim_clusters from 325 Phase 1 claims; 67/75 papers have reciprocal architecture-family assignments and 8 architecture-unspecified evaluation, corpus, or peripheral-task outliers remain. `emotion-synthesis` closed on 2026-07-30 after four Phase 1 batches and one Phase 2 synthesis pass, with 7 method_families and 17 claim_clusters from 324 Phase 1 claims; 62/73 papers have reciprocal architecture-family assignments and 11 architecture-unspecified evaluation, benchmark, or system-level outliers remain. `gan-vocoder` closed on 2026-07-30 after three Phase 1 batches and one Phase 2 synthesis pass, with 7 method_families and 17 claim_clusters from 259 Phase 1 claims; all 60 papers have reciprocal architecture-family assignments with 98 memberships. `streaming-tts` closed on 2026-07-30 after three Phase 1 batches and one Phase 2 synthesis pass, with 5 method_families and 17 claim_clusters from 247 Phase 1 claims; 51/54 papers have reciprocal architecture-family assignments and 3 architecture-unspecified evaluation or system-level outliers remain. `transformer-enc-dec-tts` closed on 2026-07-30 after two Phase 1 batches and one Phase 2 synthesis pass, with 7 method_families and 17 claim_clusters from 119 Phase 1 claims; 27/28 papers have reciprocal architecture-family assignments and one architecture-unspecified evaluation outlier remains. `singing` closed on 2026-08-02 after one Phase 1 batch and one Phase 2 synthesis pass, with 4 method_families and 17 emerging claim_clusters from 43 Phase 1 claims; 9/10 papers have reciprocal architecture-family assignments and one architecture-unspecified challenge and evaluation outlier remains. `fine-tuning` closed on 2026-08-02 after one Phase 1 batch and one Phase 2 synthesis pass, with 2 emerging claim_clusters from 4 Phase 1 claims and no method family because the two-paper threshold cannot be met. `speaker-adaptation` closed on 2026-07-29 after four Phase 1 batches and one Phase 2 synthesis pass, with 7 method_families and 17 claim_clusters from 336 Phase 1 claims; 70/79 papers have reciprocal architecture-family assignments and 9 architecture-unspecified corpus, evaluation, assistive, or peripheral-task outliers remain. `self-supervised-speech` closed on 2026-07-29 after eight Phase 1 batches and one Phase 2 synthesis pass, with 7 method_families and 17 claim_clusters from 644 Phase 1 claims; 127/146 papers have reciprocal architecture-family assignments and 19 architecture-unspecified survey, evaluation, dialogue, codec, or peripheral-system outliers remain. `voice-conversion` closed on 2026-07-28 after five Phase 1 batches and one Phase 2 synthesis pass, with 7 method_families and 17 claim_clusters from 372 Phase 1 claims; 78/87 papers have reciprocal architecture-family assignments and 9 architecture-unspecified survey, evaluation, privacy, or peripheral-system outliers remain. `neural-codec` closed on 2026-07-28 after ten Phase 1 batches and one Phase 2 synthesis pass, with 7 method_families and 17 claim_clusters from 832 Phase 1 claims; 171/183 papers have reciprocal architecture-family assignments and 12 architecture-unspecified survey, evaluation, or peripheral-generation outliers remain. `spoken-language-model` closed on 2026-07-27 after seven Phase 1 batches and one Phase 2 synthesis pass, with 6 method_families and 17 claim_clusters from 571 Phase 1 claims; 99/127 papers have reciprocal architecture-family assignments and 28 architecture-unspecified survey, benchmark, dataset, or evaluation outliers remain. `subjective-evaluation` closed on 2026-07-27 after nine Phase 1 batches and one Phase 2 synthesis pass, with 7 method_families and 17 claim_clusters from 771 Phase 1 claims; 133/180 papers have reciprocal architecture-family assignments and 47 architecture-unspecified evaluation, benchmark, dataset, or metric outliers remain. `diffusion-tts` closed on 2026-07-26 after three Phase 1 batches and one Phase 2 synthesis pass, with 7 method_families and 15 claim_clusters from 199 Phase 1 claims; 41/46 papers have reciprocal family assignments and 5 architecture-unspecified or diffusion-adjacent outliers remain. `zero-shot-tts` closed on 2026-07-26 after eleven Phase 1 batches and one Phase 2 synthesis pass, with 9 method_families and 18 claim_clusters from 903 Phase 1 claims; 187/203 papers have reciprocal family assignments and 16 infrastructure, evaluation, historical-context, or architecture-unspecified outliers remain. `prosody-control` closed on 2026-07-25 with 14 method_families and 17 claim_clusters from 404 Phase 1 claims; 82/94 papers have reciprocal family assignments and 12 low-relevance/contextual outliers remain. `instruction-conditioned-tts` closed the same day with 8 method_families and 15 claim_clusters. `autoregressive-codec-tts` closed with 13 method_families and 17 claim_clusters. `evaluation-metrics` remains the largest closed concept (285 papers); `zero-shot-tts` is second (203), followed by `neural-codec` (183) and `subjective-evaluation` (180). All 23 supported concepts are fully closed for Q3 integration. The four-entry denominator gap consists solely of the established speech-to-speech and evaluation-metrics exclusions. *(completed 2026-08-02)* Corpus-wide `papers_not_in_any_yaml`: 157 as of 2026-08-02 after recent Q4 ingestion.
- [x] Design and implement a recurring cross-concept claim-cluster reconciliation pass — **start after Q3 2025 integration is complete**, then run after each quarterly integration cycle or other large integration round. Per-concept YAMLs should retain concept-specific claims, evidence, status, confidence, and caveats, but semantically overlapping clusters need explicit relationships so renderers and field-level synthesis do not present them as independent discoveries. Scope:
  - Define a cross-concept relationship schema, including at least a canonical or `broader_claim` reference and, if needed, `related_claims` for overlaps that should not be merged.
  - Define when clusters should remain concept-local, link to a broader canonical proposition, or be merged; do not force claims together when their evidence thresholds, polarity, or scope differ by concept.
  - Build a corpus-wide audit that compares cluster meaning across all `_claims/*.yaml` files and emits review candidates for semantic duplicates or near-duplicates; automated similarity should flag candidates, not mutate claim graphs without review.
  - Extend the integration health suite to validate cross-concept references, detect broken links and cycles, and report unresolved high-similarity candidates. Existing validation only detects duplicate cluster IDs within one concept YAML.
  - Update render and field-synthesis behavior to follow canonical/broader relationships and avoid double-counting linked clusters while preserving concept-specific presentation.
  - Record each reconciliation run in `wiki/log.md`, including concepts and clusters reviewed, links or merges accepted, candidates deferred, and the triggering quarter or integration round.
- [x] Run first render pass: generated full concept pages and evidence dossiers for both currently supported `_claims/` concepts (`flow-matching`, 97 papers; `speech-to-speech`, 60 papers), updated the concept catalog and render log, and verified source coverage and provenance *(completed 2026-07-20)*
- [x] Prototype and implement two concept rendering depths from each claims YAML: **Overview** for rapid cross-concept state-of-the-art scanning and **In Depth** for detailed reader-oriented analysis. The YAML remains the exhaustive machine-readable layer; Markdown does not reproduce full claim graphs. Prototyped and promoted `speech-to-speech`, `evaluation-metrics`, `flow-matching`, and `rlhf-speech`; migrated the production catalog and render contract. Design: `docs/design/concept-rendering.md` *(completed 2026-07-24)*
- [ ] Render the remaining `singing` and `fine-tuning` Overview/In Depth pairs when their evidence supports production synthesis; both concepts already participate in the field overview and Q3 snapshot, so this does not block the completed cross-concept program.

## Wiki Quality Improvements [P1 · planned]

- [x] Run review pass on all papers flagged by `health_check.py --module ingest` — 138 papers reviewed across Interspeech 2025, ACL/EMNLP/NAACL/COLING, and arXiv; 0 errors corpus-wide; record at `docs/records/2026-06-29-health-check-review-pass.md` *(completed 2026-06-29)*
- [ ] Manual verification pass — open PDFs and spot-check the 68 flagged items (metric corrections, causal claims, "first" claims, specific quantitative ranges) recorded in `docs/records/2026-06-29-health-check-review-pass.md`; correct any confirmed errors in the wiki pages; prioritise metric corrections first
- [ ] Run page quality audit — adoption claims in Field Significance, wrong abstract callout types, field_significance.type mismatches, citation verb phrases in Context sections, spurious self-supervised-speech tags; the automatable subset is handled by the Pipeline Health Suite ingest module; this item covers remaining targeted editorial review for foundational and high-significance pages
- [ ] Improve in-corpus citation rendering: (a) wikilinks should render as `[[id|Name]]` so Quartz displays them as bracketed `[Name]` anchors consistent with academic citation style, not bare inline text; (b) named models and systems (WaveNet, VITS, HiFi-GAN, etc.) that have a corpus page should link directly via `[[id|WaveNet]]` rather than appearing as prose followed by a separate paper ID reference ("WaveNet [2609.03499]" → `[[2609.03499|WaveNet]]`); update ingest agent spec and writing style guide, then run a targeted fix pass on high-traffic pages first
- [x] Standardize `related_concepts` frontmatter serialization across all paper pages — found 2026-07-19 while building a Q3-scoped per-concept integration coverage table. Three different YAML serializations coexisted across the 640 pages, with no clean before/after cutover (23 separate ingest days each contained a mix, so it was per-invocation agent drift, not a one-time format change): bracket unquoted `[flow-matching, zero-shot-tts]` (275 pages), bracket quoted `["flow-matching", "zero-shot-tts"]` (348 pages), and YAML block-list (`related_concepts:` / `  - flow-matching`) (6 pages). All three were valid YAML and parsed identically under `yaml.safe_load` — `health_check.py` and `corpus_summary.py` already parsed the frontmatter as real YAML, so pipeline tooling was unaffected; the risk was any future hand-rolled script or manual grep assuming a single format (an ad-hoc script built for the coverage table above undercounted flow-matching's Q3-scoped paper count by roughly half before the bug was found). **Resolved 2026-07-20**: chose bracket-unquoted as canonical, consistent with `task`/`architecture`, which already use unquoted brackets corpus-wide with no drift. (a) Documented under a new "Frontmatter List Formatting" section in `docs/content.md` — the field lives in wiki page frontmatter, not `raw/metadata/` JSON, so the note sits with the page templates rather than `docs/schemas/metadata.md`. (b) `scripts/normalize_related_concepts.py` rewrote the 354 non-canonical pages (348 quoted + 6 block-list) to bracket-unquoted form, touching only the `related_concepts` line(s) per file; verified via `git diff` that no other content changed, and `health_check.py` (all modules) passed with 0 errors before and after. (c) Updated `speech-generation-ingest-agent`, `speech-generation-lightweight-ingest-agent`, and `speech-generation-review-agent` SKILL.md specs with an explicit "never quote, never block-list" instruction next to the allowed-slugs list.
- [ ] Standardize `task` frontmatter serialization across all paper pages — found 2026-08-11 during Q1 2026 ingest batch 9 (`2601.13948`) while fixing a one-off quoted `task: ["VC"]`. The 2026-07-20 `related_concepts` resolution above assumed `task`/`architecture` were already unquoted corpus-wide with no drift; that assumption was wrong for `task` — a corpus-wide grep found 213 of ~726 pages use bracket-quoted `task: ["TTS", "codec"]` form against 513 using canonical bracket-unquoted `task: [TTS, codec]`. Not yet confirmed whether `architecture` has the same drift. Since `health_check.py`/`corpus_summary.py` parse frontmatter via real YAML, pipeline tooling is unaffected the same way `related_concepts` was; the risk is the same class as before (hand-rolled scripts/greps assuming one format). Resolve the same way: (a) confirm canonical form (bracket-unquoted, for consistency with `related_concepts`), (b) check whether `architecture` also drifts and include it in scope if so, (c) write/extend a normalization script analogous to `scripts/normalize_related_concepts.py`, (d) update the three ingest/lightweight-ingest/review SKILL.md specs to explicitly cover `task` (and `architecture` if affected) alongside the existing `related_concepts` "never quote" instruction, since they apparently didn't prevent this drift for `task`.
- [x] Repair flow-matching.yaml (malformed YAML: paper entries appear after trend_notes instead of under papers) — verified 2026-07-18: not actually malformed, top-level key order is correct (`concept` → `last_updated` → `paper_count` → `papers` → `claim_clusters` → `method_families` → `reassessment_queue` → `open_questions` → `trend_notes`); this item was stale *(verified resolved 2026-07-18)*
- [ ] Migrate 8 wiki pages from arXiv to canonical conference IDs (dedup pass 2026-06-29; OpenReview metadata already updated with `wiki_page_id` pointers); do after integration pass to avoid broken links:
  - 2411.19842 → iclr-2025-4YpMrGfldX (Scaling Transformers for Low-Bitrate Speech Coding)
  - 2409.00750 → iclr-2025-ExuBFYtCQU (MaskGCT)
  - 2409.06666 → iclr-2025-PYmrUQmMEw (LLaMA-Omni)
  - 2502.07243 → iclr-2025-anQDiQZhDP (Vevo)
  - 2501.01957 → neurips-2025-8PUzLga3lU (VITA-1.5)
  - 2503.14345 → neurips-2025-MVlKSYR7HX (MoonCast)
  - 2510.00981 → iclr-2026-kYkfCs4ZAH (FlexiCodec)
  - 2508.16790 → neurips-2025-wHsFqmM1rp (TaDiCodec)
- [ ] Resolve duplicate page pairs found during the Q2 2026 ingest (both sides full ingested pages, neither flagged `is_duplicate`); resolve the F5-TTS way (proceedings ID canonical) and repoint citations. User deferred these, so don't do them during the Q2 sweep. A corpus-wide title-match pass would likely find more:
  - MELLE: `2407.08551` (arXiv) and `2025.acl-long.65` (ACL), found 2026-10-17
  - SALM-Duplex: `2505.15670` (arXiv) and `interspeech-2025-0874` (Interspeech), found 2026-10-17
  - DualCodec: `2505.13000` (arXiv) and `interspeech-2025-0468` (Interspeech), found 2026-10-20 (SpeechJudge ingest)
  - SLAM-Omni: `2412.15649` (arXiv) and `2025.findings-acl.115` (Findings of ACL 2025), found 2026-10-31 (PRIME-Speech `2606.30944` ingest, which cites the Findings version)
  - Speech-LM survey ("Recent Advances in Speech Language Models: A Survey"): `2410.03751` (arXiv) and `2025.acl-long.682` (ACL), found 2026-11-14 (AgentSteerTTS ingest, which cites the ACL version)
  - LLaMA-Omni2: `2505.02625` (arXiv, Q2 2025) and `2025.acl-long.912` (ACL, Q3 2025; intended canonical), found earlier and confirmed 2026-10-19. Both IDs sit in five concept YAMLs (`autoregressive-codec-tts`, `neural-codec`, `spoken-language-model`, `streaming-tts`, `speech-to-speech`), the published `2025-Q3` snapshot, the registry and the run records. The claims already treat the pair as one data point, so claim content and support thresholds should not change; the cost is the wide edit, the immutable snapshot and its YAML digests, and re-rendering. Do all pairs in one integration-side pass and run the reconcile health check before and after
- [ ] Decide on a task term for speech generation with no text input (lip/video-to-speech, brain-signal-to-speech), e.g. `V2S`. Pages currently on the `task: [TTS]` fallback (2026-10-19): `2602.11477` (SLD-L2S), `interspeech-2025-1478` (LightL2S), `2025.findings-naacl.130` (DiVISe), `interspeech-2025-1334` (MiSTR, iEEG), `2604.15923` (HiCoDiT), `2606.20457` (class-conditional spoken-digit diffusion on SC09, 2026-12-01); `interspeech-2025-0656` (EEG-based VC) is tagged VC. If added: update `docs/schemas/vocabulary.md`, retag the pages and index rows, and decide whether integration needs a matching concept. Text-driven TTS with visual conditioning stays `TTS`. Deferred by the user; revisit as the count grows
- [ ] Related vocabulary gap: no task term for speech-understanding speech LLMs with no speech output. Pages on the `task: [SCA]` fallback: `2508.07273` (paralinguistic understanding), `iclr-2026-wbttgzp7MT` (EmotionThinker, speech emotion reasoning; user kept `[SCA]` 2026-10-21). Decide alongside the no-text-input term above
- [ ] Vocabulary gap: no task, `field_significance.type` or canonical metric term (AUC, TPR@low FPR) for privacy and security attacks on speech generation models. Pages on fallbacks (user, 2026-11-22): `2607.16870` speaker inversion on speech-LM tokenizers (`task: [SCA]`), `2608.10405` denial-of-service on a speech LM (`[SCA]`), `2609.01723` membership inference on fine-tuned TTS (`[TTS]`, typed `empirical-benchmark` + `evaluation-contribution`). Decide alongside the other vocabulary gaps; revisit as the count grows
- [ ] Vocabulary gap: no `architecture` term for neural controlled/ordinary differential equations (continuous-time dynamics). Page on fallback (user, 2026-11-25): `2609.11725` NCDE acoustic model inside StyleTTS 2, tagged with the host system (`transformer-enc-dec, diffusion, GAN, hybrid`) and the CDE named in prose. Decide alongside the other vocabulary gaps once more pages need it.
- [ ] Design a mechanism for editing already ingested or integrated papers (a living wiki). Today a correction to a page can ripple into claim YAMLs, the registry, immutable snapshots with input digests, and rendered pages, with no supported path for it. Raised 2026-10-19 while resolving the Q2 verification queue (duplicate pairs, concept-tag removals, task/metadata divergence). Deferred by the user
- [ ] Decide whether paper-page `task` or metadata `task` is authoritative. As of 2026-10-19, 210 of 935 ingested records have a page `task` that differs from the metadata `task` (e.g. `2604.20842` page `[SCA, evaluation]` vs metadata `[TTS, evaluation]`; `2603.17231` page `[VC]` vs `[TTS]`). Metadata `task` is filter-stage output and the ingest skill never writes it back; `docs/schemas/metadata.md` has no rule. Options: document the page as authoritative and sync metadata with a script (check the metadata invariant first, since `task` is not a pipeline-state field), or leave the filter value alone and document the divergence. Deferred by the user
- [ ] Re-check M5-TTS `2611.10162` if an arXiv v2 appears (2026-12-25): the metadata abstract reports "a 10-listener evaluation" that v1 (the ingested PDF) does not contain; the page follows v1 (no human MOS, no `subjective-evaluation`). If v2 adds the test, review the page against it (the ingested-version-stays-canonical rule still applies to dates).
- [ ] Write wiki/about.md: 3-repo structure, project philosophy, ingest pipeline overview, how to contribute or report errors; link from wiki/index.md

## Infrastructure [P1 · planned]

- [x] Ingest 5 accepted papers that sat in already-closed quarters: resolved 2026-10-04 by the version-date rule; 2409.18512, 2502.14145, 2507.13563, 2601.04029 and 2601.11329 now carry v2/v3 dates in Q2 2026 and are picked up by the Q2 sweep.
- [x] Migrate ingested records to the canonical paper-date rule, scoped to 2026 onward — done 2026-10-16: `apply_date_rule.py --ingested-from 2026-01-01 --apply` migrated 175 ingested records (39 `published_date` changes, 15 moved from 2026-Q1 to Q2) and synced `published_date`/`month` in the 39 affected paper pages; no claim YAML carries 2026 dates. Ingested records from 2025 and earlier are deliberately left on legacy dates (decision 2026-10-16), so the frozen Q3 2025 snapshot and existing claim YAML are unchanged and `health_check.py --module metadata` keeps reporting them as legacy warnings. Four proceedings-venue records without a known conference date (2301.12503, 2510.21209, 2512.14653, 2512.17356) default to the preprint date.
- [ ] Treat LREC as a main venue in `scripts/fetch/acl.py` — found 2026-10-22: the LREC 2026 main-proceedings XML is fetched as a co-located workshop, so `2026.lrec-1.*` records get `venue: workshop` / `venue_type: workshop`. The 13 existing records were repaired by hand on 2026-10-22 (`raw/pipeline_log.md`); add `lrec` to the main-venue handling (and `_CONF_META` if a day-level date is known) so future fetches write `LREC` / `conference`. Co-located LREC workshops (SIGUL, PoliticalNLP, ...) stay `workshop`.
- [ ] **Keyword filter misses on general-NLP venues (found 2026-12-17)** — `config/keyword_filter.yaml` (one title term or two abstract terms) is tuned for arXiv's speech categories; on EMNLP/IJCNLP-AACL 2026 it passed 66 of 7,749 papers and dropped 248 speech-word titles, among them clearly in-scope tokenizer, speech-editing, full-duplex and voice-bank papers (39 kept by hand triage). Work: (1) re-check the ACL 2026 and EACL 2026 fetches (2026-08-23) the same way (speech-word titles the filter dropped, hand triage, `acl.py --include-ids`); Q3 records found there join the Q3 stream before Q3 integration freezes its manifest; (2) decide whether to add venue-specific include terms (speech editing, speech tokenization, full-duplex, voice agent, spoken language model) for ACL venues rather than widening the shared arXiv filter.
- [ ] Extend fetch coverage — add ICASSP, ASRU, and SLT fetchers (listed in AGENTS.md coverage but no scripts exist yet)
- [ ] Resolve parse quality review: 8 papers flagged for offline PDF spot-check (raw/parsed/parse_quality_review.md); blocked on user results before --force re-runs
- [ ] Backfill pre-2026 workshop `published_date`/`month` placeholders — found 2026-08-23 while fetching ACL 2026: `scripts/fetch/acl.py` used to hardcode every co-located-workshop paper to `canonical_venue = "workshop"` with no per-workshop date lookup, so any freshly-written workshop record (any year) got a `YYYY-01-01`/`month: None` placeholder unless it happened to already exist as a dated arXiv preprint that got conference-ID-enriched instead. Fixed going forward (2026-08-23: `iter_papers` now falls back to the Anthology XML's own `<meta><month>/<year>`, verified against cached XML), and the 49 newly-fetched 2026 records were backfilled in the same session. Pre-2026 years' workshop records were **not** backfilled — confirmed 24 of 103 corpus-wide `workshop`-venue records still carry the placeholder (month is null) as of 2026-08-23; needs a scoped pass: re-parse each affected record's cached (or re-downloaded) Anthology XML volume with the fixed logic and update `month`/`published_date` in place, nothing else.

## Pipeline Health Suite [P1 · in-progress]

Single command (`python scripts/health_check.py`) serving two roles: a test suite that validates pipeline outputs at each stage (run post-pass to catch problems before they accumulate), and a health dashboard that tracks overall knowledge base state. One module per stage, each independently runnable via `--module`; a `--report` flag writes `STATUS_DASHBOARD.md` from the combined output, replacing the standalone dashboard script. Serves as the source of truth for corpus counts — static counts in index.md and overview.md should be driven from this output rather than maintained manually.

- [x] Build scripts/health_check.py entry point: runs all modules or a named subset via `--module`; exit 0 on clean, 1 with per-module failure report; `--id` scopes ingest, `--concept`/`--phase` scope integrate, `--wiki-dir` overrides the wiki root *(completed 2026-06-19, extended 2026-07-15)*
- [x] Add agents module (`scripts/checks/agents.py`): validates the shared `AGENTS.md`/`CLAUDE.md` contract, six repository skills, Claude adapters, renderer naming, portable paths, and required references; runs in the default full suite and directly via `--module agents` *(completed 2026-07-20)*
- [ ] Add `--report` flag to the entry point: writes STATUS_DASHBOARD.md with per-module pass/fail summary, corpus counts, and health signals — not yet built; some older docs/backlog text referenced it as if it existed
- [ ] Build fetch module (scripts/checks/fetch.py): metadata JSON parses; required fields present (id, title, published_date, status, venue); status values in allowed set; no duplicate IDs across metadata files; title-based collision detection (canonical priority: proceedings ID > arXiv); absorbs the planned dedup check script
- [ ] Build parse module (scripts/checks/parse.py): accepted papers have local PDF in raw/papers/; parsed entries have paper.md; paper.md not suspiciously short (< 100 lines — flag for manual review); references.json has non-zero count (flag if 0, cross-reference against known exceptions in parse_quality_review.md); assets/ present if figures referenced in paper.md; metadata.json abstract non-null (flag if null)
- [x] Build ingest module (scripts/checks/ingest.py): frontmatter parses; required fields and sections present; controlled vocabulary values valid (field_significance.type, tasks, tags against vocabulary.md); claims have inline source citations (§N.N format); figure links point to existing assets; related_concepts slugs exist; wikilinks use [[id|Name]] format; paper appears in wiki/papers/index.md; Tier 2 stubs have citation stub callout *(completed 2026-06-19)*
- [ ] Extend the ingest module with a `related_concepts` completeness check (distinct from the slug-validity check above): cross-reference each paper's `task`/`architecture` frontmatter tags against `related_concepts` and flag papers missing an expected concept link. This is a known recurring ingest-agent bug (task/architecture tags dropped from `related_concepts` despite repeated prompt fixes — recurred 3x in session 6 alone) that prompting alone hasn't fixed; the integration agent's Phase 1 discovery trusts `related_concepts` with no fallback, so an undetected omission means a paper silently never enters a concept's claim graph
- [x] Build integrate module (scripts/checks/integrate.py): 26 checks across Phase 1 + Phase 2 (25 designed + `paper_id_is_string`, added after testing surfaced a float-coercion hazard on unquoted arXiv IDs); `--concept` (not `--id`) scopes to one YAML, `--phase` forces Phase 1/2; `config/health_check.yaml` added for the canonical concept registry and staleness threshold; `scripts/checks/_base.py` extended (`concept`, `phase` fields) and `health_check.py` output generalized (no longer hardcoded to ingest's `papers_checked` stat key); §2.1/§2.3/§2.5/§6/§8/§10 of `docs/design/pipeline-health-suite.md` reconciled with the actual implementation; tested clean against the real `flow-matching.yaml` and against injected-defect fixtures *(completed 2026-07-15)*
- [x] Build render module (`scripts/checks/render.py`): validates Overview and In Depth frontmatter, required sections, reciprocal links, YAML paper count and digest date, generation provenance, citation membership, catalog entries, and target lengths; missing renders remain warnings so newly integrated concepts can await rendering; legacy evidence dossiers are not required *(completed 2026-07-24)*
- [ ] Build corpus module (scripts/checks/corpus.py): metadata status:ingested but missing wiki page; wiki page exists but no metadata (orphaned page); count mismatches across wiki/index.md, overview.md; broken wikilinks across all pages; this module's output is the authoritative source for corpus counts in STATUS_DASHBOARD.md
- [ ] Fix static counts — replace hardcoded paper/concept counts in wiki/index.md, overview.md, and evidence digests with values computed by the corpus module; run as part of `health_check.py --report` after each ingest or integration pass
- [ ] Wire into pre-commit or pre-push hook in wiki content repo

## On-Demand Venue Reports [P2 · deferred]

Venue pages (`wiki/venues/`) were removed from the automated ingest pipeline 2026-07-15 — auto-generated per-venue-year pages were mostly thin paper listings (e.g. "arXiv 2023" as an assortment of unrelated papers), while a handful of hand-enriched pages (e.g. "Interspeech 2025") showed real value once a venue has enough ingested papers to support genuine trend synthesis. Replace with an on-demand generator invoked by request for a specific venue-year, not auto-updated per ingest.

- [ ] Design an on-demand venue report generator (agent or script): input a venue + year, read all ingested papers for that venue-year from `wiki/papers/`, synthesise dominant themes/clusters (not just a paper listing) — similar quality bar to the existing `2025-interspeech.md` write-up
- [ ] Decide the trigger threshold (e.g. only venues with N+ ingested papers) so isolated arXiv preprints don't get a report
- [ ] Decide whether venue pages get linked back into `wiki/index.md` once the generator exists, and where

## Citation Leaderboard [P2 · deferred]

Quarterly snapshot pages ranking the top N most-cited papers in the corpus, updated each quarter to show ranking movement — new entries, risers, and fallers.

- [ ] Decide N (50 vs 100) and page structure: one rolling page (`wiki/reports/top-cited.md`) with historical tables, or one page per quarter (`wiki/reports/top-cited-YYYY-QN.md`) with a summary index
- [ ] Build `scripts/wiki/top_cited.py`: reads `raw/citation_index.json`, counts in-corpus citations per paper, ranks top N, emits a markdown table with columns: Rank, ▲▼ (delta vs previous quarter), Paper, Venue, Year, In-Corpus Citations
- [ ] Define quarterly snapshot format in `raw/citation_snapshots/YYYY-QN.json` so deltas can be computed across quarters without regenerating from scratch
- [ ] Generate first snapshot (label it with the current quarter at time of first run)
- [ ] Add to render pipeline or health_check.py so it can be regenerated on demand

## Dashboard [absorbed into Pipeline Health Suite]

`STATUS_DASHBOARD.md` is generated by `health_check.py --report`. No standalone dashboard script needed.

## Briefs [P2 · deferred]

Short, decision-oriented memos generated from the claim graph. Implement after claim layer is stable.

- [ ] Define brief template (stub in docs/content.md)
- [ ] Create wiki/briefs/ directory in wiki content repo
- [ ] Generate first briefs: flow-matching-vs-ar-codec-tts, tts-evaluation-metrics-that-matter, best-open-weight-zero-shot-tts

## Datasets and Benchmarks Catalogue [P2 · deferred]

No concept covers datasets or benchmarks: they are marked only by `field_significance.type`
(`dataset-contribution`, 247 pages; `empirical-benchmark` / `evaluation-contribution`, 446) and
`task: evaluation`, so a corpus paper such as CVSS-X `2609.13413` surfaces only through a method
concept (user question, 2026-11-26). Concepts gather claims; datasets mostly need cataloguing.

- [ ] Generate catalogue pages (e.g. `wiki/datasets.md`, `wiki/benchmarks.md`) from existing page
  tags, listing each resource with domain, languages, size and the papers that use it; no new
  tagging. Decide scope (corpus-paper datasets only, or also `datasets_train` / `datasets_eval`
  mentions) and whether it is a script output or a render-agent page

## Editorial Quality Pass [P2 · deferred]

Targeted quality upgrades for high-value pages. Blocked on Content Stage Implementation — generation tracking requires rendered concept pages to exist first.

- [ ] Add generation frontmatter tracking to concept pages and overview.md (model, date, infra commit)
- [ ] Run Opus quality pass on foundational paper pages (≥10 in-corpus citations: VITS, VALL-E, HiFi-GAN, Voicebox, EnCodec, WavLM)
- [ ] Run Opus quality pass on mature concept pages (≥15 papers; start with flow-matching, autoregressive-codec-tts)

## Tiered Wiki Pages [P2 · deferred]

Compress incremental papers to a single-paragraph summary as corpus scales; frontmatter retained for search and comparisons; promotable on citation gain. Define trigger criteria before starting.

- [ ] Define promotion/demotion criteria (candidate: 0 in-corpus citations after 6+ months, no concept back-link) and add tier field to wiki/index.md
- [ ] Build pruning agent or script to generate candidate list for user approval before any demotion
- [ ] Run initial tier assignment pass

## Corpus Scope Extension: Spoken Dialog Understanding [P2 · deferred]

Current scope test is subject-matter relevance to TTS/VC/SCA *generation*; this rejects pure understanding/tracking
papers (DST, diarization, ASR) even when they're architecturally part of the same spoken-dialog-agent stack
(2510.09424 DST accepted only via one-off user override, 2026-07-18 — see raw/review_queue.md). User wants to
eventually broaden the controlled vocabulary to cover spoken dialog agents beyond speech generation (e.g. a
`dialog-understanding` or similar concept/task term), so that already-accepted-and-parsed papers in this space can
be let into the corpus on their own terms instead of needing a scope override each time. Not scoped yet — needs a
vocabulary design decision (docs/schemas/vocabulary.md) before any filter/ingest behavior changes.

- [ ] Define the new controlled-vocabulary term(s) for spoken-dialog-understanding tasks (DST, turn-taking, intent
      tracking) distinct from TTS/VC/SCA generation
- [ ] Decide whether this is a new `task` value, a new `concept`, or both
- [ ] Consider a turn-taking concept (user, 2026-11-14; now tracked in "Candidate Concepts and Tags" above): first candidates are the ingested turn-taking evaluation
      pages TurnNat `2607.01345`, SPEARBench `2607.05365`, `2606.31055` and Phoenix-VAD `2509.20410`, which
      currently carry only `evaluation-metrics` or speech-LM slugs
- [ ] Re-review papers previously rejected/flagged under the FAMA/MLC-SLM pattern once the vocabulary exists, to see
      which would now qualify on their own merits (not retroactively, just going forward)

## Research Project: Subjective Evaluation Practices at Scale [P2 · exploratory]

User idea (2026-12-26), still being thought through: an analysis paper on how speech-generation papers run
subjective evaluations, as a successor to Wester, Valentini-Botinhao and Henter, "Are we using enough listeners? No!
An empirically-supported critique of Interspeech 2014 TTS evaluations" (Interspeech 2015,
https://www.isca-archive.org/interspeech_2015/wester15c_interspeech.pdf). That paper surveyed one venue (Interspeech
2014: 188 papers matched "synthesis", 64 synthesized speech and ran a subjective evaluation), coded listener numbers
per MOS and preference test (more than 60% of papers drew conclusions from fewer than 20 listeners; about 40% of
studies used 1-10), listed details papers omit (listener demographics, language, sentence domain, number of test
samples, question asked, listening conditions), and re-analysed Blizzard 2013 data (stable MOS naturalness needs more
than 30 listeners; 150 judgements per MOS value as a minimum; volunteers noisier, experts diverge from the general
population). **The main advantage now is scale:** agent-assisted coding, as in this wiki, can cover thousands of papers
across venues and years instead of one proceedings volume.

- [ ] Decide the framing: (a) a focused, Wester-style analysis of evaluation practice (counts, reporting gaps,
      thresholds met), possibly with a like-for-like Interspeech 2014 vs 2025/2026 replication; or (b) a broader,
      more survey-like "how to evaluate generated speech" paper (subjective and automatic methods, LLM judges,
      recommendations), with the practice analysis as one part.
- [ ] Coding scheme from the Wester checklist plus their omitted-details list, extended for current practice:
      test types (MOS, CMOS, SMOS, MUSHRA, AB/ABX, preference, ranking), listeners per test, judgements per system,
      test samples, listener type and nativeness, platform (crowdsourcing or lab), listening conditions, question
      wording, references and anchors, confidence intervals and significance tests, and substitutes for listeners
      (predicted MOS such as UTMOS, LLM or audio-LLM judges, human checks that only validate an automatic judge).
      Check how many papers meet the 30-listener and 150-judgement thresholds.
- [ ] Shares its data layer with the `listening_test` page field (Candidate Concepts and Tags, taxonomy review,
      `subjective-evaluation` proposal option C): let the coding scheme define that field.
- [ ] Corpus: the wiki corpus is relevance-filtered, so a replication needs its denominator from the full proceedings
      index. Select venues from metadata venue fields (`venue`, `peer_reviewed_venue`), not ID prefixes: many
      Interspeech papers live under arXiv IDs (2026-12-26: 122 `interspeech-2025-*` and 68 `interspeech-2026-*` page
      IDs). Freeze and document the corpus.
- [ ] Validity for publication: agent extraction verified by human coding on a stratified sample (report agent-human
      agreement per variable; full verification of key variables); a written coding manual; release the coded
      dataset.
- [ ] Possible pilot: about 30 Interspeech 2026 papers, agent extraction plus the user's hand coding, to measure
      agreement before scaling.
- [ ] Optional empirical part (outside the wiki pipeline): re-analyse public listening-test data to update listener
      and judgement thresholds for crowdsourced MOS (candidate datasets to be checked).

## Candidate Concepts and Tags [P1 · gate before each quarter's integration manifest freeze]

Register of possible new concept slugs, task terms and scope-note changes surfaced during ingest. **Promotion rule
(user, 2026-12-24):** ingest never adds a slug or task term. It tags the closest existing slug, records the paper
here, and queues the call. Candidates are promoted only at a quarter boundary, as a gate before the next integration
manifest is frozen (`docs/integration-protocol.md` §2), once enough papers support them. Promotion means adding the slug
to the vocabulary/registry, `config/health_check.yaml` and the agent skills with a usage rule, back-tagging the
listed pages through review, and letting integration and render build the concept. Candidates not promoted stay here
for the next boundary.

**Next gate: before freezing the Q4 2026 integration manifest.**

- [ ] **Taxonomy review of existing slugs and task tags** (user, 2026-12-26; runs at the same gate, see
      `docs/integration-protocol.md` §2). Categories should evolve with the field: under-used or overlapping tags may
      be merged or deprecated, overgrown ones split.
  - [ ] Write `scripts/taxonomy_report.py`: for every concept slug and task tag, pages per quarter, share of each
        quarter's pages (normalizes for quarter size), four-quarter trend, claim-cluster count from `_claims/`, and
        pairwise co-occurrence; include the candidates above (pages listed) so promotions and deprecations are
        decided side by side.
  - [ ] Review triggers (flag for discussion only): under about 2% of a quarter's pages for two quarters running,
        or under 5 pages a quarter; over about 40% of pages (too broad to discriminate); most pages also carry one
        other tag (merge candidate). Calibrate the thresholds on the first report.
  - [ ] Decision options per flagged tag: keep (stable niche), merge, split, rename, deprecate (stop tagging new
        pages, keep existing tags). Record each with a successor mapping and date in the vocabulary/registry so
        snapshots stay immutable and trend reports can bridge old and new slugs.
  - [ ] First-pass signals from a raw count of 1,648 pages (2026-12-26, Q4 2026 partial): fading
        `disentanglement` (79 pages in 2025Q3, 3 in 2026Q4), `speaker-adaptation` (61 to 6), `voice-conversion`
        and task `VC` (77 to 12); vestigial concept slugs `foundation-lm` and `distillation` (2 pre-2025 pages each)
        and the `fine-tuning` stopgap (22); small but stable `singing`, `transformer-enc-dec-tts`; very broad
        `subjective-evaluation` (717, about 44% of pages; see the proposal below)
        and `evaluation-metrics` (585); growing `rlhf-speech`, `instruction-conditioned-tts`,
        `autoregressive-codec-tts`.
  - [ ] **Proposal for `subjective-evaluation`** (user, 2026-12-26; decide at the Q4 gate). Not a deprecation
        candidate: its share reflects how central listening tests are, and it is undercounted, because the
        six-slug cap drops it first (2026-12-26: CaDiS `2611.38447`, Emilia2 `2611.13614`). The problem is that
        `_claims/subjective-evaluation.yaml` (384 papers, 18 clusters) mixes evaluation-methodology findings
        (automatic metrics diverge from perception, MOS context and population sensitivity, pairwise vs MOS
        discrimination, confounded speaker similarity, listener bias, LLM judges vs humans, conversational
        evaluation) with system claims that a listening test happened to confirm (codec/vocoder perceptual
        ceilings, quality-speed tradeoffs, preference optimization gains). Two changes together:
    - [ ] **B. Narrow the concept** to papers whose contribution concerns human evaluation itself (protocols,
          listener effects, reliability, crowdsourcing, bias, human vs automatic or LLM judges). Re-scope the claim
          YAML: keep the methodology clusters, move system claims to their own concepts. Expected size 50-100 papers.
    - [ ] **C. Structured listening-test field on every page**, outside the slug cap, e.g.
          `listening_test: {used, types: [MOS, CMOS, SMOS, MUSHRA, AB, ABX, preference, ranking], raters,
          rater_type: crowd/expert/native, platform, stimuli, ci_reported, significance_tested}` ("not reported"
          where absent). Supports corpus counts on how papers collect subjective metrics: share of papers with human
          tests per quarter, protocol mix over time, how often rater counts, confidence intervals and significance
          tests are reported. Cost: page-schema change (docs/schemas, ingest skill and standing block, health
          check); backfill of about 1,650 pages by a scripted first pass over parsed papers (test types, rater
          counts), with review only where the extraction is uncertain. Also decide where the counts are reported
          (a recurring evaluation-practices section in quarterly reports, or a standing page).

- [ ] **`turn-taking`** (concept): turn-taking prediction, endpointing and end-of-turn detection, and full-duplex floor
      control for spoken conversational agents. Pages currently tagged by proximity only. Candidates: Triadic VAP
      `interspeech-2025-2660`, turn-taking survey `2025.iwsds-1.27`, Phoenix-VAD `2509.20410`, prosodic/lexical cues
      `2601.13835`, DualTurn `2603.08216`, Endpoint Anticipation `2606.13450`, `2606.31055`, TurnNat `2607.01345`,
      SPEARBench `2607.05365`, TurnBench `2608.25218`, Full-Duplex-Bench `2503.04721`, DuplexGen
      `2026.emnlp-main.2618`, FSM full-duplex `2026.emnlp-main.995`, MINT VAP `2026.mint-1.6` and ASR-encoder prosody
      for end-of-turn detection `2611.02602`, and real-time short-response selection `2611.09057` (2026-12-25; the
      last three carry only `self-supervised-speech`). Word-level full-duplex floor control on a frozen LLM `2611.14774` (accepted 2026-12-26, not yet ingested: text-level full-duplex turn-taking LM Duplex-Qwen3-4B `2612.28729`)
      (2026-12-25). Related cleanup,
      held for the same gate: Triadic VAP carries `spoken-language-model` and `speech-to-speech`, which the current
      rules would not allow (no LLM; not dialogue generation, S2ST or a cascade). Overlaps the Spoken Dialog
      Understanding item below; decide them together.
- [ ] **`text-frontend`** (concept): see "Text Front-End Concept" below.
- [ ] **`V2S`-style task term** (speech from video, lips or brain signals): see the Content Stage item; pages use the
      `task: [TTS]` fallback and are flagged in each session's verification queue (e.g. FlexLTS `2026.emnlp-main.737`).
- [ ] **S2ST task rule**: `[TTS]` vs `[SCA]` split; see "Tag Schema Audit" below.
- [ ] **Other gaps** (watermarking, assistive and pathological speech, efficient synthesis, speaker representations,
      synthetic-data recipes, dubbing and timing, listener perception, evaluation-only analyses): see "Tag Schema Audit".
      Added 2026-12-25: speech-LM safety and adversarial robustness (prosody-driven jailbreaks `2607.26541`, tagged
      `spoken-language-model` only; first page on the topic, and similar safety-internals papers were rejected as out
      of scope), and audio LLM as judge as an evaluation method (suggested at BAEmpEval `2026.findings-aacl.121`).
- [ ] **`speech-editing`** (concept): the paper's own system modifies a region or attribute of existing speech (content,
      emotion, prosody, pauses, paralinguistics) while preserving the rest, and evaluates the edit; a benchmark running
      editing systems on real audio also qualifies. Not whole-utterance resynthesis or VC, nor infilling used only as
      pretraining. Briefly promoted on 2026-12-24 and reverted the same day under the rule above. Candidates:
      dots.tts.edit `2608.02673`, SpeechEdit `2601.12480`, AuK `2609.08936`, Step-Audio-EditX `2511.03601`,
      SpeechEditBench `2026.emnlp-main.1151`, VoiceCraft `2403.16973`, Route-DMD `2611.08011` (distilled AuK
      student, MMAE editing scores; 2026-12-25), audio editing survey `2026.findings-aacl.78` (2026-12-25), VoxCanvas-41M `2611.08251`
      (instruction-based editing dataset; 2026-12-25), DialInstruct-TTS `2611.13875` (span-level revision across turns by
      masked flow inpainting; 2026-12-25) (grep titles and abstracts for more).
- [ ] **Low-resource language adaptation** (concept, name open, e.g. `low-resource-tts`): adapting a pretrained TTS
      model to a new, low-resource language (LoRA or full fine-tuning, data recipes), evaluated in that language only, so
      `multilingual-tts` does not apply and `speaker-adaptation` does not fit. Surfaced 2026-12-25 by Swarlekha
      `2612.02468` (Chatterbox for Nepali). Check related pages before the gate (Irish `2610.38384`, AmhTTS
      `2026.winlp-main.7`, DRC-TTS `2610.38316`, SEAM `2026.findings-emnlp.254`, Antalia-2 Mini `2611.13811`
      (Turkish, synthetic-data distillation; 2026-12-25); grep for more) and decide against the
      `fine-tuning` stopgap.
      Broader framing (user, 2026-12-25): cover any TTS work that extends to new languages, whether or not one
      system is trained across them. Two options for the gate: (a) widen the `multilingual-tts` scope note to
      "multilingual and language-expansion TTS" (single-language adaptation, per-language model families such as
      Ninada `2611.10035`, 12 languages from 24 single-language VITS models behind a router), keeping claims about
      cross-lingual transfer as their own clusters; or (b) a separate language-expansion concept next to an unchanged
      `multilingual-tts`. Either way, re-check the pages that the strict rule excluded (2026-10-22 single-language
      adaptation precedent).
- [ ] **`streaming-tts` scope note** (2026-12-25): the slug has no written scope note (only the list in
      `config/health_check.yaml`). Write one at the gate: what counts as streaming (incremental text input,
      chunked or frame-synchronous output, measured latency) versus fast offline synthesis. Test cases: `2611.12501`
      (incremental-synthesis timing in simultaneous speech translation), `2611.14774` (frame-synchronous talker),
      Ninada `2611.10035`.
- [ ] **TTS bias and fairness audits** (concept, name open, e.g. `tts-fairness`): demographic disparity in synthetic
      output (speaker diversity, gender or age bias across prompts). Surfaced 2026-12-25 by speaker diversity in
      instruction-guided TTS `2611.19030` (tagged `instruction-conditioned-tts`, `evaluation-metrics`). Check related
      pages before the gate (gender bias calibration `2610.09831`; grep for more).
- [ ] **Conversational TTS** (concept, name open, e.g. `conversational-tts`; user, 2026-12-25): TTS conditioned on
      multi-turn dialogue history (text, speech, sometimes visual context) so the next turn's emotion and prosody fit the
      conversation. Currently spread across `autoregressive-codec-tts`, `emotion-synthesis` and, when an LLM reads the
      history speech, `spoken-language-model`. Candidates: AuEmoChat `2607.15755`, FacialTalker `2607.24430`, Chain-Talker
      `2025.findings-acl.101`, UniTalker `2508.04585`, conversational TTS with cascaded prompting `2604.08709`,
      DialInstruct-TTS `2611.13875`; about 35 TTS pages mention conversational speech synthesis (grep before the gate).
      Decide together with a possible **voice agents** concept (user, same date): a split of the dialogue sub-paradigm of
      `speech-to-speech` (244 pages) covering cascaded and end-to-end voice agents, which would overlap the `turn-taking`
      candidate and the `SCA` task tag. Both would be concept slugs, not task tags.
- [ ] **Non-verbal vocalization generation** (concept, name open, e.g. `nonverbal-vocalization`): laughter, breaths,
      coughs and similar tokens in TTS output, currently tagged `emotion-synthesis` by proximity (SynParaSpeech
      `2509.14946`, NVSpeech `2508.04195`). Surfaced 2026-12-25 by cross-token transfer `2611.19145`. Check related
      pages before the gate (`2508.05385`, NV-Bench `2603.15352`, NVBench `2604.16211`, `2604.17435`, `2610.25942`;
      grep for more).
- [ ] **Continuous-latent autoregressive TTS** (tag or concept, name open, e.g. `continuous-ar-tts`; user,
      2026-12-26): autoregressive TTS that predicts continuous latents (VAE latents, mel frames or continuous speech
      tokens, usually with a diffusion or flow-matching head per step) instead of discrete codec tokens. Currently tagged
      `autoregressive-codec-tts` by precedent (DiTAR `2502.03930`, VibeVoice `iclr-2026-FihSkzyxdv`), which misstates
      the token space. Surfaced by Tenlai-TTS 2.0 `2611.29226` (verification queue, 2026-12-26: kept on the precedent).
      Other candidates: InstructTTS-OPD `2611.33937` (DiTAR-style base) and possibly CaDiS `2611.38447` (block-causal
      chunk diffusion); grep architecture/related_concepts for continuous-latent autoregressive pages before the gate.
      Decide: a concept slug (split from `autoregressive-codec-tts`), an architecture tag, or a scope-note widening of
      `autoregressive-codec-tts`; and whether masked generative models (MaskGCT `2409.00750`, Emilia2-NAR `2611.13614`,
      currently `architecture: [diffusion]` by the 2026-12-13 precedent) need their own term at the same time.

## Tag Schema Audit [P2 · deferred]

User, 2026-12-13: a page that earns no concept tag signals a gap in the tag inventory, not a page without a
concept, so ingest now adds the closest existing slug rather than leaving `related_concepts` empty (applied in the
2026-12-13 queue: `interspeech-2026-1443` +`fine-tuning`, `interspeech-2026-1777` +`multilingual-tts`). That is a
stopgap; audit the schema to see where it should grow. 33 paper pages had `related_concepts: []` on 2026-12-13.

- [ ] List the pages with empty `related_concepts`, plus pages whose only slug is a near-miss (the stopgap above,
      `subjective-evaluation`-only pages, and `2026.iwslt-1.12`-style evaluation pages), and group them by topic
- [ ] Candidate gaps seen during the Q3 2026 sweep (2026-12-12/13): text front end (see the section below);
      watermarking and provenance (`interspeech-2026-2165`); benchmarks of others' systems with no system of their
      own (`interspeech-2026-0998`, `-1777`); pathological and assistive speech such as electrolaryngeal VC
      (`interspeech-2026-1882`, `-1942`, `-2150`); efficient or low-power synthesis (spiking `interspeech-2026-1086`);
      speaker representations for generation (`interspeech-2026-0942`); synthetic-data and data-curation recipes
      (`interspeech-2026-1227`, `-1443`, `-2050`); dubbing and timing control (`interspeech-2026-1407`); listener
      perception of synthetic voices (`interspeech-2026-0894`, `-1479`); evaluation-only analyses of others' TTS output
      kept on `evaluation-metrics` as the closest slug although nothing is validated against listeners
      (`interspeech-2026-2730`, `2609.36974`; user 2026-12-14); off-the-shelf TTS used as a data-generation tool
      (`2607.10790`)
- [ ] Task tags for speech-to-speech translation are inconsistent: of 33 S2ST pages about 15 use `[TTS]`
      and 10 `[SCA]` (direct non-LLM models mostly `[TTS]`, e.g. `interspeech-2026-2384`, `2601.16023`; LLM-based
      mostly `[SCA]`). Decide a rule or a dedicated task value
- [ ] For each group decide: new slug with a scope note in docs/schemas/vocabulary.md and a concept stub, widen an
      existing scope note, or leave untagged by design; also check whether `task` values need the same review
      (see the spoken-dialog scope section above)
- [ ] Re-tag affected pages through review, and replace the stopgap tags where a better slug now exists

## Text Front-End Concept [P2 · deferred]

The vocabulary has no concept for the TTS text front end (grapheme-to-phoneme conversion, text normalization,
homograph and polyphone disambiguation). Pages whose subject is the front end carry only incidental slugs: the Korean
G2P engine `interspeech-2026-0887` (user, 2026-12-12) is tagged only `gan-vocoder`, from its VITS testbed. About 81
paper pages mention G2P or grapheme-to-phoneme, mostly in passing; the number genuinely about the front end is unknown.

- [ ] Count the pages whose main contribution is a front-end component (G2P, normalization, polyphone/homograph
      disambiguation, pronunciation lexicons), starting with `interspeech-2026-0887`
- [ ] If there are enough, add a slug (e.g. `text-frontend`) to docs/schemas/vocabulary.md with a scope note, seed a
      concept stub, and tag those pages via review
- [ ] Decide whether the concept also covers text-side preparation of TTS input beyond G2P and normalization (spoken-style
      rewriting, prosodic markup). Candidates accepted 2026-12-17 (Q4 2026, not yet ingested): `2026.emnlp-main.381`
      written-to-spoken rewriting with graded orality control (narrow accept: dataset and method aimed at TTS input, not a
      precedent for general LLM output-style papers). Ingested with only incidental slugs: `2611.06403` Ruby-OPD
      (Japanese Ruby pronunciation control for flow-matching TTS; only `flow-matching`, 2026-12-24); `2611.30927`
      SpeechSplice (training-free pronunciation control by encoder hidden-state replacement; only
      `subjective-evaluation`, `evaluation-metrics`, 2026-12-26); `2611.37197` Japanese spoken-written reading gap
      (HardToRead dataset and SpeechFreq-Yomi benchmark; only `autoregressive-codec-tts`, `evaluation-metrics`,
      2026-12-26); `2611.29455` PAWP-TTS (rule- and lexicon-based bilingual English-Nepali front end, 2026-12-26)
