# Archive

Completed features, moved here from BACKLOG.md when all tasks are done.
Each entry records the completion date, a prose summary of the outcome, and the completed task list.

---

## Ingest: chronological sweeps through Q4 2026 and venue onboarding [completed: 2026-12-28]

Moved from BACKLOG.md on 2026-12-28 after the Q4 2026 sweep ingested every accepted record (corpus 1,708 pages). Covers the chronological ingestion of every quarter from Q3 2025 to Q4 2026, the OpenReview dedup pass, the Q1 2026 stragglers, the EMNLP and IJCNLP-AACL 2026 onboarding (fetched, deduplicated, re-dated and filtered 2026-12-16/17, the accepted records ingested in the Q4 sweep), the 2026-12-26 arXiv recheck, and the ingestion part of both citation-discovery refreshes. The Q4 quarter close and the catch-up integration of the discovery pages stay open in BACKLOG.md.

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
- [x] **arXiv recheck of 2026-08-10 to 2026-08-19 (found 2026-12-26)** — done 2026-12-26 (both sources): 2 new records, SceneTTS-Bench `2609.26255` (submitted 2026-08-13, announced in September; accepted, a Q3 2026 late addition, entry below) and TTS-Q `2610.12474` (v1 2026-08-11, fetched v3 dated 2026-10-20, so Q4). *(completed 2026-12-26)*
- [x] **EMNLP 2026 proceedings published: fetch, re-date, onboard (found 2026-12-01; do before the Q2 integration manifest is frozen)** — EMNLP 2026 (Budapest, **October 24–29, 2026**, so Q4 2026) is on the ACL Anthology (main 2,704, Findings 2,478, industry 266, demos 86 papers), and the corpus has no EMNLP 2026 fetch (0 records). The only EMNLP 2026 handling so far is the pending-acceptance sentence on preprint pages. A 2026-12-01 title match of the anthology index against the corpus (exact or ≥0.85 similarity; retitled versions slip past it, so every count below is a minimum: 2 of 8 spot-checked titles were retitles) found:
  - **Ingested Q3 2026 pages that leave Q3 for Q4** (in no claim YAML, so re-dated under the date rule; pages keep the preprint content and gain `url_peer_reviewed` plus the italic note, no re-ingest; their "accepted to EMNLP 2026; this page summarizes the arXiv preprint" sentence becomes stale): main/industry `2606.10581` ParaBridge (`2026.emnlp-main.235`), `2609.01246` Ready to Speak (`.248`), `2608.23791` EmoTra-TTS (`.736`), `2607.19810` SimulS2ST-Omni (`.1135`), `2608.28970` Diagnose-Then-Refine (`.1229`), `2605.29948` HoliTok (`.1308`), `2609.01016` Phrase-Localized LCG (`.1325`), `2609.08390` AV-STE (`.1486`), `2609.10765` French full-duplex benchmark (`2026.emnlp-industry.137`); Findings `2609.23729` TTS-Guard (`2026.findings-emnlp.236`), `2606.02739` EntangleCodec (`.851`), `2608.27848` cross-lingual prosody (`.1253`); retitle found by hand `2606.31247` FlexiSLM (`2026.emnlp-main.497`). **Done 2026-12-16** by the Q3 quarter-close venue check (`docs/records/2026-12-16-q3-venue-check.yaml`): these 13 plus TokenMapper `2609.12563` (AACL-IJCNLP 2026 Findings) re-dated to Q4, stale sentences removed. Correction: `2608.16053` DuplexGen is not `2026.emnlp-main.2618` (different title and authors) and stays in Q3.
  - **Ingested Q2 2026 pages that leave Q2 for Q4** (in no claim YAML; **must be re-dated before the Q2 manifest is frozen**, otherwise they enter Q2 claim YAMLs with the wrong date and freeze there): `2604.16287` NaijaS2ST (`2026.emnlp-main.665`), `2605.29859` MELD (`.1584`), `2605.27984` KVoiceBench (`2026.findings-emnlp.1878`), `2606.03241` S2ST benchmarking (`.2194`).
  - **Frozen earlier pages** (in claim YAMLs; venue link and italic note only, dates unchanged): `2603.16783` SpokenUS, `2603.23938` OmniACBench, `2601.19952` LTS-VoiceAgent, `2508.02013` SpeechRole, `2510.10774` ParsVoice, `2510.22588` UltraVoice, `2512.04720` M3-TTS.
  - **Accepted, not yet ingested:** `2609.33742` DuraS2ST (`2026.emnlp-main.1525`, 10/10 authors) switched to the ACL version and re-dated Q3 → Q4 at the 2026-12-01 pre-flight; `2608.09930` (`2026.emnlp-main.1857`) is already dated Q4.
  - **Not in the corpus:** about 165 EMNLP 2026 titles with speech/audio keywords; most are ASR, hate-speech or audio-understanding work, roughly 25-30 look in scope (e.g. TTS-Hub, TTS2 test-time scaling, Findings SEAM, BiMTokenizer, LoSATok, StreamAlign, SpeechEditBench, FlexLTS lip-to-speech, the sparse emotion-control circuit in LLM-TTS, multi-neighbor token prediction for codec LMs, S2M-Inject, AP-GRPO, full-duplex interactivity alignment and Model Interruption Bench, MENASpeechBank, Voice of Australian-AI), some of them likely retitled versions of corpus records. They land in Q4 2026.

  **Progress 2026-12-17:** steps (1) to (4) done for EMNLP 2026 and IJCNLP-AACL 2026 (`acl.py --events`, co-located workshops included): 69 new records (39 of them hand-triaged keyword misses), 6 duplicates rejected after the author screen (FlexiSLM, HoliTok, `.1857`, the retitled full-duplex survey `2606.19453`, M3-TTS, TTSR), 14 frozen pages linked with dates unchanged (the four Q2 pages above were frozen by the Q2 integration before this ran, so they keep their Q2 dates). Remaining: step (5), filter the 63 pending records, download and parse. Step (6) is moot (Q2 integration closed).

  Work: (1) add `("EMNLP", 2026): {"date": "2026-10-24", "month": 10}` to the hardcoded date table in `scripts/fetch/acl.py` (it stops at 2025; the known fetcher date-table gap) and check how Findings and industry/demo volumes are dated; (2) fetch EMNLP 2026 main, Findings, industry and demos; (3) dedup against the whole corpus with the author screen for retitles (existing arXiv record canonical; the ACL record `is_duplicate`), which also yields the complete list of affected pages; (4) re-date the unfrozen pages (Q2 and Q3 above, plus any found by the author screen) with a reviewed overrides YAML in `docs/records/` through `scripts/migrate_peer_reviewed_versions.py` (dry run, then `--apply`; move its appended log lines into the dated section), update page frontmatter, card, `papers/index.md` rows and the stale pending-acceptance sentences; add links and notes to the frozen pages; (5) filter the new records, download and parse the accepted ones into the Q4 2026 queue; (6) tell the Q2 integration stream to regenerate its manifest after step 4. The lists above came from the anthology event page (`aclanthology.org/events/emnlp-2026/`) and the Findings volume page; step 3 supersedes them.
- [x] Bootstrap Q4 2026 (October–December) — operating record `Q4_2026_INGESTION_SESSIONS.md` created 2026-12-16 (24 accepted, 23 parsed; 14 ingested via the Q3 venue check). Fetch window locked to 2026-12-15 (user, 2026-12-17; the rest of December at the quarter close). EMNLP and IJCNLP-AACL 2026 fetched 2026-12-17 (63 pending filter). To do: filter those; arXiv top-up 2026-10-01 to 2026-12-15 (cs.SD/eess.AS and cs.CL) with dedup, filter and review; re-parse DuraS2ST `2609.33742`; downloads and parse; then the chronological sweep. **Done:** fetch, filter, downloads and parse finished 2026-12-19, arXiv top-up 2026-12-26; all 259 accepted Q4 records ingested by 2026-12-28 (record `Q4_2026_INGESTION_SESSIONS.md`). *(completed 2026-12-28)*
- [x] **Citation-discovery 2026Q3 refresh (2026-12-16)** — 7 papers not in the corpus, user approved all with the suggested tiers: Tier 1 Glow-TTS `2005.11129`, InstructTTS `2301.13662`, MMS `2305.13516`, kNN-VC `2305.18975`, StyleTTS 2 `2306.07691`; Tier 2 SUPERB `2105.01051`, DNSMOS P.835 `2110.01763`. Fetched, downloaded and parsed. **Ingested 2026-12-16** (CD-10: 5 Tier 1 pages after the peer-reviewed-version pre-flight, 5 switched to NeurIPS/ISCA/JMLR PDFs, InstructTTS and DNSMOS P.835 kept as arXiv text with venue links; CD-11: 2 Tier 2 stubs). Remaining: all date from 2020-2024, before the integrated Q3 2025 cut-off, so they join the catch-up integration with the 2025Q3–2026Q2 discovery pages. Record: `docs/records/2026-12-16-discovery-quarterly-top100-2026Q3.md`, manifest `docs/records/2026-12-16-discovery-fetch-manifest.md`. Ingestion part complete; the integration part moved to the corrective-integration item in BACKLOG. *(ingest completed 2026-12-16)*
- [x] **Citation-discovery catch-up, 2025Q3–2026Q2 refresh (2026-11-22)** — `scripts/discover/citation_quarterly_top.py` found 40 highly cited papers not in the corpus (the June run missed title-only citations); user approved all 40 (24 Tier 1 incl. WavLM, HuBERT, wav2vec 2.0; 16 Tier 2). Metadata written (34 arXiv via `citation_discovery_fetch.py`, 6 hand-built), 36 PDFs downloaded and parsed. Progress 2026-11-24: 25 ingested (15 Tier 1, 10 Tier 2) after applying each paper's peer-reviewed venue and date (protocol section 2). To do: ingest the remaining 8 Tier 1 pages and 3 Tier 2 stubs (venue check first), interleaved with the Q3 sweep by session (the user picks the stream at session start; sessions are not mixed); the new pages date from 2014 to 2023, before the integrated Q3 2025 cut-off, so they need a catch-up integration pass like StellarTTS; get PDFs by hand for `icassp-2001-pesq`, `icassp-2010-stoi` (IEEE), and source text for `cstr-vctk-2019` and `keithito-ljspeech-2017` (dataset pages, no paper); `citation_discovery_fetch.py` generalized 2026-12-16 (quarters from the manifest header, `--tier`/`--role`). Record: `docs/records/2026-11-22-discovery-quarterly-top100-2025Q3-2026Q2.md`; procedure: `docs/citation-discovery.md`, protocol section 10 **Complete 2026-11-29: 40 of 40 ingested** (STATUS.md); the integration part moved to the corrective-integration item in BACKLOG. *(ingest completed 2026-11-29)*

---

## Q3 2026 integration [completed: 2026-12-28]

The September review closed with 377 assigned papers and four intentional exclusions from
concept assignment. Six health modules passed against 1,678 cataloged pages. Content `a797b3c`
includes the frozen report and preserves Q4 ingestion. The [session record](docs/records/2026-12-16-q3-2026-integration-sessions.md)
lists the four late discoveries for the corrective pass. Site publication is tracked separately.

- [x] **Q3 2026 integration** — Reviewed all 1,160 memberships across 23 concepts and closed
  6,223 reconciliation decisions. Published the 1,318-paper snapshot, report, overview and
  23 concept pairs. Preserved all later ingestion records.
- [x] Validate the manifest, catalog, snapshot, report and navigation before release.

<details>
<summary>Original Q3 work item and checkpoint history</summary>

- [x] **Q3 2026 integration** — Dedicated infrastructure and content worktrees were created from
  released `main`; the full health baseline passes. A deterministic preview identifies 381
  eligible pages, 377 assigned pages, 4 intentionally unassigned pages, and 1,160 memberships
  across all 23 concepts. Canonical-date preflight completed with zero errors on 2026-12-16; the
  historical corrective queue was deferred until after publication, the largest-queue-first order
  was approved, and the tracked manifest was frozen and verified. `subjective-evaluation`,
  `flow-matching`, `zero-shot-tts`, `spoken-language-model`, `evaluation-metrics`,
  `autoregressive-codec-tts`, `self-supervised-speech`, `neural-codec`, `speech-to-speech`,
  `multilingual-tts`, `emotion-synthesis`, `rlhf-speech`, `prosody-control`, and
  `instruction-conditioned-tts`, `voice-conversion`, `diffusion-tts`, `gan-vocoder`,
  `disentanglement`, `streaming-tts`, `fine-tuning`, `speaker-adaptation`,
  `transformer-enc-dec-tts`, and `singing` are complete through Phase 2. Concept integration is
  closed across all 23 concepts and the frozen Phase 1 manifest is exact at 1,160/1,160
  memberships. Transformer encoder-decoder TTS added 14 Q3 entries and singing added the final 12;
  reviewed cross-concept reconciliation followed. See the
  [Q3 integration session record](docs/records/2026-12-16-q3-2026-integration-sessions.md).

</details>

## Q2 2026 integration [completed: 2026-12-16]

- [x] **Q2 2026 integration** — Completed all 573 memberships across 23 concepts, finalized all
  5,629 reconciliation candidates, published the immutable Q2 snapshot, refreshed all concept
  pages and the field overview, and generated the Q2 quarterly report. See
  [the Q2 integration session record](docs/records/2026-11-28-q2-2026-integration-sessions.md).
  *(completed, merged, and deployed 2026-12-16)*

## Q1 2026 Content Cycle [completed: 2026-11-28]

Integrated 115 Q1 papers across 453 memberships in 22 concepts and released the updated wiki.
The [archived Q1 integration log](docs/records/2026-11-08-q1-2026-integration-sessions.md) preserves the review decisions and release checkpoints.

- [x] Complete both integration phases against the frozen manifest.
- [x] Finalize 5,314 reconciliation decisions: 919 accepted, 4,395 rejected, and zero pending or deferred.
- [x] Refresh and validate the concept pages and field overview.
- [x] Freeze the 783-paper snapshot and publish the [Q1 quarterly report](https://wiki.msamribeiro.com/reports/quarterly/2026-q1).
- [x] Validate the merged release, publish content, infrastructure, and site, and align both ingestion branches.

## Q4 2025 Content Cycle [completed: 2026-11-01]

Complete the first quarter-over-quarter update after the closed Q3 synthesis program. Scope is
canonical `published_date` from `2025-10-01` through `2025-12-31`, inclusive. The full operating
record is archived at
`docs/records/2026-11-01-q4-2025-integration-and-synthesis-sessions.md`.

- [x] Phase 1 integration — add every eligible Q4 paper to each applicable concept YAML in
  oldest-first batches of at most 20 papers per concept. Baseline: 174 non-Tier-2 Q4 paper pages,
  172 with canonical concept assignments, 22 affected concepts, and approximately 660 missing
  concept-paper entries
- [x] Phase 2 synthesis — after each concept's Q4 Phase 1 queue closes, update claim clusters,
  method families, reassessment items, open questions, and trend notes from the complete YAML
- [x] Validate the completed Q4 claim graphs — concept-scoped checks after every pass, followed by
  the corpus-wide integrate health check and an exact Q4 candidate-versus-YAML closure audit
- [x] Correct late Q4 Phase 1 drift discovered after the original closure — import the two late
  proceedings-dated pages (`2605.18001`, `2605.25504`), sync the later `singing` and `neural-codec`
  concept tags on `2512.14653` and `2512.00451`, add 8 paper-concept entries across 7 concepts,
  and close the current exact audit at 173 eligible non-Tier-2 pages with 0 missing memberships
- [x] Run targeted corrective Phase 2 synthesis for `gan-vocoder`, `voice-conversion`,
  `subjective-evaluation`, `emotion-synthesis`, `diffusion-tts`, `singing`, and `neural-codec`
- [x] Run bounded corrective reconciliation for cluster changes caused by the late Q4 evidence;
  preserve the finalized original Q4 run as the audit trail and refresh derived evidence for the
  automatic-judge, multiattribute-disentanglement, semantic–acoustic-hierarchy, and
  multidimensional-evaluation broader claims
- [x] Run `2025-Q4` cross-concept reconciliation — generate deterministic candidates only after
  all concept integrations close; review in themed batches, obtain explicit human decisions, and
  finalize with no pending candidates before using new relationships downstream
  - [x] Generate the deterministic human-review run: 3,946 pending candidates across eight themes;
    the reviewed Q3 registry remained byte-for-byte unchanged
  - [x] Review all eight themes, beginning with evaluation, and resolve the Q4-induced derived
    evidence drift in existing broader claims through explicit human decisions; evaluation is
    complete with 98 accepted, 624 rejected, and 0 deferred decisions across 722 candidates; seven
    themes and 3,224 candidates remained after evaluation; efficiency is now complete with 28
    accepted, 129 rejected, and 0 deferred decisions across 157 candidates, leaving six themes and
    3,067 candidates; speaker triage is complete with 67 proposed acceptances, 889 proposed
    rejections, and 0 deferrals; the first three speaker bundles approved 47 decisions covering
    reference conditioning, cross-lingual identity/accent, disentanglement/attribute leakage,
    singing timbre/pitch transfer, and speaker trade-offs/robustness/metrics; all 889 audited speaker
    rejections are applied, closing the theme with 67 accepted and 889 rejected decisions and
    leaving five themes and 2,111 candidates pending overall; the complete 677-candidate
    controllability is complete with 111 accepted, 566 rejected, and 0 deferred decisions; its 61
    new direct relationships and 50 carry-forward decisions preserve existing reviewed authority
    without duplicate registry entries; robustness review has started with 3 existing-authority
    carry-forwards, 6 multilingual/generalization relationships, and 6 low-resource/representation
    transfer relationships approved; the text/pronunciation/alignment bundle added 4 acceptances
    and 2 rejections; the remaining 133 robustness candidates are now audited into 21 proposed
    acceptances across four semantic bundles and 112 proposed rejections across two categories;
    robustness is complete with 40 accepted, 114 rejected, and 0 deferred decisions; three themes
    and 1,280 candidates remain; all 1,014 codecs/language-modeling candidates are now audited into
    101 proposed acceptances across nine broad bundles and 913 proposed rejections across two
    categories; all 101 proposed acceptances across the nine broad bundles are approved, including
    20 existing-authority carry-forwards and 81 new direct relationships; all 913 audited
    rejections are applied, closing codecs/language modeling and leaving streaming/agents (138)
    and post-training (128), 266 candidates total; streaming/agents is now audited into 42 proposed
    acceptances across six broad bundles and 96 proposed rejections across two categories; the 9
    existing-authority carry-forwards, 8 incremental-reasoning/latency links, 8 explicit-interaction/
    turn-taking links, 5 unified/low-rate-interface links, 5 interaction-evaluation/context links,
    and 7 Q4-strengthened full-duplex links are approved; the 96 categorized rejections are also
    applied, closing streaming/agents at 42 accepted and 96 rejected; post-training is audited into
    51 proposed acceptances across six broad bundles and 77 proposed rejections across two
    categories; the 28 existing-authority carry-forwards are approved without duplicate registry
    entries; the 5 post-training capability extensions are approved, adding four members to the
    preference-post-training synthesis and one direct supports link; the 4 preference-data and
    reward-control links are approved, adding three unique qualifying members to the synthesis;
    the 9 reward-trade-off and evaluator-limit links are approved as new direct relationships;
    the 4 speech-text capability and instruction-adaptation links are approved as new direct
    relationships; the final guidance/control trade-off link is approved; all 51 proposed
    acceptances are resolved; the final 44 Q3 agent scope-gap reaffirmations and 33 low-semantic-
    overlap rejections are applied, closing post-training at 51 accepted and 77 rejected and the
    complete Q4 run at 538 accepted, 3,408 rejected, 0 deferred, and 0 pending
  - [x] Finalize and validate the run with no pending candidates
- [x] Regenerate every stale concept Overview/In Depth pair from the Q4-updated YAMLs; include the
  still-missing production pairs if their evidence supports useful synthesis. Progress:
  `gan-vocoder`, `voice-conversion`, `subjective-evaluation`, `emotion-synthesis`, `diffusion-tts`,
  `singing`, `neural-codec`, `evaluation-metrics`, `zero-shot-tts`, `spoken-language-model`,
  `speech-to-speech`, `autoregressive-codec-tts`, `multilingual-tts`, and
  `self-supervised-speech`, `flow-matching`, `prosody-control`, `streaming-tts`, and `rlhf-speech`
  plus `speaker-adaptation`, `disentanglement`, `instruction-conditioned-tts`, and
  `transformer-enc-dec-tts` fully regenerated through 2026-11-01. All 22 existing pairs are
  current; `fine-tuning` now has its first evidence-bounded production pair, closing concept
  rendering at 23/23 current pairs.
- [x] Regenerate the field overview from all 23 concept YAMLs and the human-approved reconciliation
  registry, deduplicating linked claims and paper evidence while preserving local caveats
  *(completed 2026-11-01: 668 unique papers, 2,892 memberships, 444 local clusters, 373 approved
  direct relationships, and 11 approved broader claims; render health 0 errors/0 warnings)*
- [x] Freeze the retrospective `2025-Q4` snapshot and publish the Q4 quarterly report; validate
  source digests, cutoff semantics, provenance, indexes, and supersession rules *(completed
  2026-11-01: 668 included papers, 497 baseline, 171 Q4 activity; snapshot and report validators
  pass; digest `sha256:97ebbcfe40a97bc05208e9c8d7209c88a77225485310e425716d83d7f5af3b4c`)*


---

## Cross-Concept Synthesis and Temporal Reporting [completed: 2026-09-13]

Built and validated the first complete cross-concept and temporal-reporting cycle over all 23 Q3
concept graphs. The rollout added canonical publication dates, an advisory reconciliation audit,
explicit human-review authority, a reviewed relationship registry, an immutable retrospective Q3
snapshot, a 23-concept field overview, a snapshot-backed Q3 report, and guarded trend/venue report
foundations. The full record is archived at
`docs/records/2026-09-13-cross-concept-synthesis-and-temporal-reporting.md`.

- [x] Add reconciliation, snapshot, temporal-reporting, and generation-provenance contracts
- [x] Backfill and validate 2,226 canonical publication dates without semantic YAML changes
- [x] Score all 78,475 cross-concept pairs and preserve 2,049 review candidates deterministically
- [x] Correct the initial agent-only adjudication and obtain human dispositions for all 110 proposed acceptances
- [x] Finalize 49 human-approved direct relationships and 11 human-approved broader claims
- [x] Freeze the immutable retrospective `2025-Q3` snapshot over 497 unique papers and 406 local clusters
- [x] Regenerate the field overview from all 23 concepts with deduplicated broader synthesis
- [x] Publish the snapshot-backed Q3 2025 report with activity, evidence change, and adoption separated
- [x] Require at least two ordered snapshots for trend reports and fail clearly with only Q3
- [x] Add canonical inclusive venue selection and an evidence-backed anti-inventory quality gate
- [x] Validate tests, health, compatibility, provenance, snapshot/report binding, and 1,386 synthesis-page wikilinks
- [x] Record future triggers: reconcile after each quarterly integration or other large integration round;
      publish a trend only after a second comparable snapshot; publish venue reports only on explicit
      request when the selected evidence passes the synthesis gate

## Ingest & Integration Pipeline [completed: 2026-06-17]

Built the full multi-agent ingest architecture. Per-paper ingest agent writes one wiki page with
no cross-paper work; integration agent handles concept YAML updates; lightweight stub agent handles
Tier 2 citation-discovery papers. Ingested all 338 papers across sessions 12–47: 176 standard
papers, 96 Tier 1 CD full pages, 66 Tier 2 CD stubs. Ran 11 integration passes covering 276
papers. Architecture since redesigned (2026-06-18) into the three-stage ingest → integrate →
render pipeline documented in docs/content.md.

- [x] Build speech-generation-ingest-agent (per-paper, paper-scoped)
- [x] Build speech-generation-integration-agent (cross-paper, concept YAML)
- [x] Build speech-generation-lightweight-ingest-agent (Tier 2 stubs)
- [x] Build speech-generation-filter-agent (relevance scoring)
- [x] Separate ingest from integration (session 14 — no concept pages during ingest)
- [x] Ingest 176 standard papers (sessions 12–46)
- [x] Ingest 96 Tier 1 CD papers (2026-06-16)
- [x] Ingest 66 Tier 2 CD stubs (2026-06-17)
- [x] Run integration passes 1–11 (276 papers integrated; all 24 concept stubs seeded)

---

## Parse Pipeline Implementation [completed: 2026-06-08]

Built the full PDF-to-markdown parsing pipeline using Docling (chosen over the original
GROBID+Marker stack for better table/figure handling and single-dependency setup). Converted
all 875 standard papers in 30 batches with 0 failures, then all 162 citation-discovery papers
in 5 further batches. Multiple `_REFS_HEADER_RE` patches applied for non-standard reference
headers. Parse design documented in docs/design/parsing-pipeline.md.

- [x] Build convert_paper.py (single-paper Docling converter with MPS/CPU fix)
- [x] Build batch_convert.py (batch orchestrator with --ids, --force, --retry-failed, --status)
- [x] Build make_batch_queue.py (queue generation with --sync flag, --batch-size 40)
- [x] Parse 875 standard papers (batches 1–13, 2026-05-22 → 2026-06-06); 0 failures
- [x] Parse 162 citation-discovery papers (batches 14–18, 2026-06-08); 0 failures
- [x] Apply _REFS_HEADER_RE patches (French headers, numbered Bibliography, letter-prefix headings)
- [x] Rebuild citation index: 21,262 entries, 652+50 merges, 4 override groups

---

## Corpus Cleanup [completed: 2026-06-18]

Reorganised `docs/` into a coherent structure (stage docs at root, `design/`, `schemas/`, `records/`),
moved all one-off session logs and analyses into `docs/records/` with date-prefixed filenames,
deleted the unused `scripts/filter/agent.py` (replaced by the Claude Code filter subagent), and
cleaned the repo root down to five files: `CLAUDE.md`, `README.md`, `STATUS.md`, `BACKLOG.md`, `ARCHIVE.md`.

- [x] Review docs/THOUGHTS_FOR_IMPROVEMENTS.md — archived to docs/records/2026-06-18-thoughts-for-improvements.md
- [x] Move root session files to docs/records/ with date-prefix (GPT suggestions, flow-matching experimental, action plan, schema redesign)
- [x] Archive INGEST_OPT_EXPERIMENT.md → docs/records/2026-05-29-ingest-opt-experiment.md
- [x] Archive WIKI_USES.md → docs/records/2026-05-27-wiki-uses.md
- [x] Delete scripts/filter/agent.py (unused; replaced by speech-generation-filter-agent subagent)
- [x] Update all references to moved/deleted files across docs/, agent specs, and scripts/

---

## Wiki Structural Fixes & Review Agent [completed: 2026-06-19]

Resolved all structural errors surfaced by the Pipeline Health Suite ingest module. Quoted 327
unquoted `id:` fields in paper frontmatter (arXiv float-parse bug). Fixed 191 bare ID cells and
193 plain title cells in `wiki/papers/index.md` to use `[[id]]` wikilinks and `[title](papers/id.md)`
markdown links; removed 1 blank row breaking table rendering. Added `_check_index_document()` to
the ingest health module and patched both ingest agents to strip blank rows from the index table
and always emit quoted IDs going forward. Added `> [!info] Citation Stub` callout to all 65 Tier 2
pages and updated the lightweight ingest agent to emit it on all future writes. Wrote the
`speech-generation-review-agent` spec — a targeted quality review agent that audits any existing
Tier 1 page against the full expected page template, corrects frontmatter, adds missing Field
Significance and Claims sections with `*(§N.N)*` citations, and evaluates figures.

- [x] Quote all `id:` fields in wiki paper frontmatter — 327 files patched; both ingest agents updated to always emit quoted id; blank-line stripping added to index table write in both agents
- [x] Fix paper index wikilink format — 191 ID cells → `[[id]]`, 193 plain titles → `[title](papers/id.md)`, 1 blank row removed; `_check_index_document()` added to health_check ingest module
- [x] Add `[!info] Citation Stub` callout to all Tier 2 paper pages — 65 pages patched retroactively; lightweight ingest agent updated to emit callout on all future writes; health check updated from `[!note]` → `[!info]`
- [x] Write speech-generation-review-agent spec — validates all sections against a complete expected template, corrects frontmatter, adds missing Field Significance and Claims with inline citations, evaluates figures; designed for reuse with any model

---

## Documentation Restructure [completed: 2026-06-18]

Split the monolithic CLAUDE.md (~400 lines mixing contract, templates, and workflows) into a
thin operating contract (~134 lines) plus four stage-specific docs in `docs/`. Introduced
BACKLOG.md and ARCHIVE.md for structured feature tracking. Redesigned the content stage from
a two-pass (ingest + integrate) pipeline to a three-stage pipeline (ingest → integrate → render),
with `wiki/_claims/{slug}.yaml` as the single source of truth for all generated wiki pages.
Wrote the new render agent spec; updated the integration agent to write YAML only; fixed
ingest agent scope statement, duplicate check, figure selection order, and index wikilink format.

- [x] Create BACKLOG.md + ARCHIVE.md
- [x] Write docs/schemas/metadata.md
- [x] Write docs/schemas/vocabulary.md
- [x] Write docs/schemas/claims.md
- [x] Write docs/fetch.md
- [x] Write docs/parse.md
- [x] Write docs/content.md
- [x] Rewrite CLAUDE.md as thin overview (~134 lines)
- [x] Update speech-generation-integration-agent.md (YAML only; removed page-writing steps)
- [x] Fix speech-generation-ingest-agent.md (scope statement, generation_history, figure selection order, duplicate check, index wikilink format)
- [x] Write speech-generation-render-agent.md (new)
