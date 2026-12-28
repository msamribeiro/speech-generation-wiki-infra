# Project Status

Last updated: 2026-12-27

The Q3 and Q4 2025, Q1 2026, and Q2 2026 content cycles are complete through quarterly reporting.
Q2 integration, reconciliation, snapshotting, rendering, and reporting are release-ready.
Q2 2026 ingestion is complete
(162 ingested, 0 accepted, after the 2026-11-29 quarter-close venue check moved 13 pages to Q3; the two ICML/IJCAI holds moved to Q3 and were ingested on 2026-11-15); the active corpus priority is the Q3 2026
frontier. The peer-reviewed-version rule and its verified Q1 batch are complete;
Q3 fetch coverage is complete (Interspeech 2026
from ISCA on 2026-11-01; arXiv top-up through 2026-09-30 on 2026-11-07), every accepted Q3 record
has a PDF and is parsed (all 7 parse batches done 2026-11-11; the 65 arXiv-canonical Interspeech
2026 records were switched to their ISCA proceedings versions and re-parsed on 2026-11-14).

---

## Current priorities

1. Preserve the published Q4 snapshot and report as immutable historical artifacts.
2. Merge and release the completed Q2 integration branches. The cycle processed 573 memberships,
   finalized 5,629 reconciliation candidates, published the 942-paper snapshot, refreshed all 23
   concept pairs and the field overview, and generated the Q2 report. See the
   [Q2 integration record](docs/records/2026-11-28-q2-2026-integration-sessions.md).
3. Continue the corpus-wide peer-reviewed-version batches for historical frozen records, without
   duplicating the released migration path (the two Q2-held ICML/IJCAI records were re-dated and
   ingested on 2026-11-15). Since
   2026-11-11 (user decision) a page summarizes the peer-reviewed version when it is known at
   ingest, with the preprint as context (`docs/schemas/metadata.md`, "Source Version at Ingest");
   the batches cover pages already written from a preprint (link and note, no re-ingest).
4. Ingest Q3 2026. Pre-flight is complete (fetch, filter, review, downloads, parse, and the
   peer-reviewed-version check on 2026-11-11); the 65 arXiv-canonical Interspeech records were
   switched to ISCA and re-parsed on 2026-11-14. The chronological sweep is under way (batches 1-14
   on 2026-11-11 to 2026-11-14, batches A-F on 2026-11-15, batches G-I on 2026-11-21: 15 more
   pages and 5 pre-flight scope rejections; batches J-M on 2026-11-22: 20 more pages; batches Q3-A to Q3-D on 2026-11-25: 20 more
   pages; batches Q3-b32 to Q3-b35 on 2026-11-26: 20 more pages, COLM 2026 `2609.18677` re-dated to
   Q4; batches Q3-b36 to Q3-b39 on 2026-11-29: 20 more pages; batches Q3-b40 to Q3-b45 on 2026-11-30:
   30 more pages, incl. the first 18 ISCA-version Interspeech 2026 pages; batches Q3-b46 to Q3-b50 on
   2026-11-30/12-01: 25 more ISCA-version pages; batch Q3-b51 and #186-#189 of Q3-b52 on 2026-12-02:
   9 more pages; DuraS2ST `2609.33742` re-dated to Q4 (EMNLP 2026); #190 and batches Q3-b53 to
   Q3-b58 on 2026-12-07/12: 31 more pages, Phonikud `interspeech-2026-0604` recorded as the
   Interspeech version of `2506.12311`; batches Q3-b59 to Q3-b65 on 2026-12-12/13: 35 more
   ISCA-version pages; batches Q3-b66 to Q3-b73 on 2026-12-14: 41 more pages (#256-#296), DiaMoE-TTS
   `interspeech-2026-2447` recorded as the Interspeech version of `2509.22727`. **Q3 ingestion is
   complete (2026-12-14): 395 ingested, 0 accepted, queue empty.** Quarter-close venue check done
   2026-12-16 (`docs/records/2026-12-16-q3-venue-check.yaml`): 14 pages moved to Q4 (13 EMNLP, 1 AACL),
   2 re-dated within Q3, 19 accepted-unverified kept in Q3 (user decision); Q3 now 381 ingested. Citation-discovery refresh for
   2026Q3 done the same day: 7 papers approved, fetched and parsed (`BACKLOG.md`). **Q3 quarter close
   complete (2026-12-16); Q3 is ready for integration.** The 7 discovery papers were ingested the same day
   (CD-10, CD-11; corpus 1,457 pages). **Q4 2026 sweep started 2026-12-19** (operating record
   `Q4_2026_INGESTION_SESSIONS.md`): fetch window locked to 2026-12-15 (EMNLP and IJCNLP-AACL 2026
   proceedings plus the arXiv top-up, 2026-12-17), filtered and reviewed with the user, venue pre-flight
   and downloads (2026-12-18), parse complete (229/229, 2026-12-19); batch 1 of the pre-flighted 25
   ingested 2026-12-19 (4 late additions re-dated into closed quarters plus StateVC), batches 2 to 5
   on 2026-12-20 (19 pages; `2607.10162` rejected on scope; verification queue resolved; corpus 1,481
   pages); on 2026-12-21 35 more (batches 6-11, two reserves and three more pre-flighted papers;
   corpus 1,516 pages; verification queue resolved, disentanglement rule extended to ablated
   data-construction mechanisms); 169 accepted Q4 records remain. Q3 integration runs in its own
   worktree. On 2026-12-23 batches 12-17 (30 pages, #34-#63) were ingested (corpus 1,546 pages) and batches 18-19 (10 EMNLP 2026 papers) pre-flighted; the 8-item verification queue was resolved 2026-12-24 (two page edits). Later on 2026-12-24, batches 18-25 (40 pages, #64-#103) were pre-flighted and ingested (corpus 1,586 pages) and the 23-item verification queue was resolved; concept and tag changes now wait for the gate before each quarter's integration (BACKLOG "Candidate Concepts and Tags"). On 2026-12-24/25 batches 26-31 (30 pages, #104-#133) were pre-flighted and ingested (corpus 1,616 pages) and the 22-row verification queue was resolved in grouped decisions (three page edits, one metadata author fix, a clarified `zero-shot-tts` rule, and new gate candidates: conversational TTS and voice agents, language expansion, `streaming-tts` scope note, TTS fairness, non-verbal vocalization). On 2026-12-26 an arXiv top-up (Q3 recheck plus Dec 4-23) added 30 records (23 accepted and parsed, including two Q3 late additions, SceneTTS-Bench `2609.26255` and Text Judges `2612.28076`, for a later reintegration pass); arXiv coverage is tracked as fetched through 2026-12-23, settled through 2026-12-12, with a closing re-fetch at quarter close. Later on 2026-12-26 batches 32-37 (31 pages, #134-#164) and CaDiS `2611.38447` (#165) were pre-flighted and ingested (corpus 1,648 pages; Q4 199 ingested) and the 15-row verification queue was resolved in grouped decisions (four page edits; two new rules: SSL weight initialization alone does not earn `self-supervised-speech`, promised-only datasets rate at most `moderate`; new gate candidate: continuous-latent autoregressive TTS). Later on 2026-12-26 all 60 remaining accepted Q4 records were pre-flighted (batches 38-49, #166-#225). On 2026-12-27 batches 38-43 (30 pages, #166-#195) were ingested (corpus 1,678 pages; Q4 229 ingested) and the 19-row verification queue was resolved in grouped decisions (one page edit: R2Sing `2612.10275` lost `evaluation-metrics`). On 2026-12-28 batches 44-49 (30 pages, #196-#225) were ingested (corpus 1,708 pages; Q4 259 ingested, 0 accepted) and the 20-row verification queue was resolved in five grouped decisions (no page edits); `fine-tuning` added to the allowed `related_concepts` list of the ingest, lightweight-ingest and review skills. Every accepted Q4 record is now ingested. Next Q4 step: quarter close (closing arXiv re-fetch after 2026-12-31 and ingestion of any new accepts), then the concept and tag gate (BACKLOG "Candidate Concepts and Tags") before the Q4 integration manifest freeze;
   batch labels were `Q3-b{n}`). StellarTTS `2607.19859` was ingested on 2026-11-15 as a Q4 2025 page (ASRU
   2025) and waits for the catch-up Q4 integration in `BACKLOG.md`; three ACM MM 2026 papers moved
   to Q4 2026 and `2607.12725` was rejected (no speech). Procedure: `docs/ingest-protocol.md`.
5. Ingest the 2025Q3–2026Q2 citation-discovery papers, one stream per session alternating with
   the Q3 sweep (user choice at session start). 2026-11-24: 25 of 40 ingested (15 Tier 1 pages, 10
   Tier 2 stubs) after applying each paper's peer-reviewed venue and date (7 camera-ready on arXiv,
   7 switched to free proceedings PDFs and re-parsed, 10 preprints with the peer-reviewed link).
   2026-11-27: venue pass on the 11 remaining parsed records (DAC camera-ready on arXiv; Voicebox
   and SyncLLM switched to proceedings PDFs and re-parsed; six preprints with the peer-reviewed
   link, X-Codec's AAAI PDF behind a bot check; Qwen3-ASR a technical report), then 6 more pages:
   31 of 40 ingested. 2026-11-28: the last 4 records got sources (VCTK and LJSpeech as Tier 2 stubs
   from their dataset pages, PESQ and STOI from public PDFs) and X-Codec was switched to its AAAI
   proceedings PDF; 9 parsed records remain (2 Tier 1, 7 Tier 2), none waiting on the user.
   **2026-11-29: complete, 40 of 40 ingested** (UTMOSv2 and X-Codec Tier 1; CAM++, Stable Audio
   Open, Qwen3-ASR, PESQ, STOI, VCTK and LJSpeech Tier 2 stubs). Next citation-discovery refresh:
   2026Q3, at the end of the Q3 sweep.

The completed Q2 and Q3 ingest records are archived at `docs/records/2026-11-01-q2-2026-ingestion-sessions.md`
and `docs/records/2026-12-16-q3-2026-ingestion-sessions.md`; the active Q4 operating record is
`Q4_2026_INGESTION_SESSIONS.md` (bootstrapped 2026-12-16). The completed Q4 integration record is archived at
`docs/records/2026-11-01-q4-2025-integration-and-synthesis-sessions.md`.

---

## Corpus state

| Measure | Current value | Notes |
|---|---:|---|
| Metadata records | 2,408 | 1,717 ingested, 0 accepted, 691 rejected as of 2026-12-28 (30 ingested 2026-12-28). Before that: 1,687 ingested, 30 accepted, 691 rejected as of 2026-12-27 (30 ingested 2026-12-27). Before that: 1,657 ingested, 60 accepted, 691 rejected as of 2026-12-26 (32 ingested 2026-12-26). Before that: 1,625 ingested, 92 accepted, 691 rejected as of 2026-12-26 (arXiv top-up: 30 new records, 23 accepted, 7 rejected). Before that: 2,378 records, 1,625 ingested, 69 accepted, 684 rejected as of 2026-12-25 (30 ingested 2026-12-24/25). Before that: 1,595 ingested, 99 accepted, 684 rejected as of 2026-12-24 (40 ingested 2026-12-24). Before that: 1,555 ingested, 139 accepted, 684 rejected as of 2026-12-23 (30 ingested 2026-12-23). Before that: 1,525 ingested, 169 accepted, 684 rejected as of 2026-12-21 (35 ingested 2026-12-21). Before that: 1,490 ingested, 204 accepted, 684 rejected as of 2026-12-20 (19 ingested and `2607.10162` rejected on scope 2026-12-20). Before that: 1,471 ingested, 224 accepted, 683 rejected as of 2026-12-19 (2026-12-17 Q4 fetch: 69 EMNLP/IJCNLP-AACL + 238 arXiv records; filter and review 2026-12-17/18; 5 ingested 2026-12-19). Before that: 1,466 ingested, 24 accepted, 581 rejected as of 2026-12-16 (7 citation-discovery records from the 2026Q3 refresh added and ingested 2026-12-16; earlier detail: all 40 citation-discovery records onboarded 2026-11-22 now ingested: 25 on 2026-11-24, 6 on 2026-11-27, 9 on 2026-11-29; 20 Q3 sweep pages on 2026-11-29 and 30 on 2026-11-30; 25 more on 2026-12-01; 9 more on 2026-12-02), 0 review, 579 rejected (incl. five pre-flight scope rejections on 2026-11-21 (`2608.14029`, `2608.15369`, `2608.19141`, `2608.19959`, `2608.26005`), the DAFx no-speech codec `2607.12725` rejected at pre-flight on 2026-11-15, 109 Interspeech 2026 ISCA duplicates, 13 arXiv preprints of ISCA records, the ACL DisCo_Speech duplicate of `2512.13251`, the environmental-sound codec `2607.01865` rejected at ingest on 2026-11-13, and the ICML duplicate `icml-2026-icMRkTnuU7` of MOSS-Audio-Tokenizer on 2026-11-14) |
| Published paper pages | 1,708 | Unique content pages; canonical-ID pointers explain the difference from metadata marked ingested (2026-11-29: the duplicate survey page `2410.03751` merged into `2025.acl-long.682`, now a pointer; claim-YAML follow-up in `BACKLOG.md`) |
| Active accepted + ingested corpus | 1,717 | Basis of `scripts/corpus_summary.py` |
| Parsed active papers | 1,717 | Every accepted and ingested record (the 23 papers of the 2026-12-26 arXiv top-up parsed 2026-12-26; the 7 2026Q3 citation-discovery papers parsed 2026-12-16; PESQ and STOI parsed from public PDFs and VCTK and LJSpeech from dataset-page source text on 2026-11-28; the 19 Q4 2026 records were downloaded and parsed on 2026-11-13; 65 Interspeech and 1 DAFx record re-parsed from proceedings PDFs on 2026-11-14; Emo-LiPO `2606.13006` re-parsed from the IJCAI proceedings PDF on 2026-11-15) |
| Accepted and parsed, ready to ingest | 0 | All accepted Q4 2026 records ingested 2026-12-28. Before 2026-12-27: 60, all Q4 2026 (both Q3 late additions ingested 2026-12-26); none pre-flighted. Before the 2026-12-26 ingestion: 92 (91 Q4 2026 plus SceneTTS-Bench `2609.26255`; the 23 of the 2026-12-26 arXiv top-up parsed 2026-12-26, the other 69 on 2026-12-19). Before 2026-12-26: 69 (batches 26-31 ingested 2026-12-24/25). Before 2026-12-25: 99. Before 2026-12-24: 139. Before 2026-12-23: 169. Before 2026-12-21: 204. Before the Q4 fetch: 24 (0 citation-discovery papers (the 7 of the 2026Q3 refresh ingested 2026-12-16), 0 Q3 2026 (Q3 ingestion complete 2026-12-14) and 24 Q4 2026 (incl. COLM `2609.18677`, re-dated 2026-11-26, and EMNLP `2609.33742`, re-dated 2026-12-01 and awaiting re-parse); the 2025Q3–2026Q2 citation-discovery papers are all ingested (2026-11-29); interleaved with the Q3 sweep by session (user 2026-11-22); (19 parsed 2026-11-13 plus three ACM MM 2026 re-dates)) |
| Concept claim YAMLs | 23 | All canonical concepts represented |
| Concept paper entries | 3,918 | 573 Q2 activity memberships across 23 concepts |
| Claim clusters | 470 | Q2 snapshot total across 23 concepts |
| Rendered concept pairs | 23/23 current | Every canonical concept has a current Overview and In Depth page |
| Current field overview | Complete for Q2 | 23 concepts, 942 unique papers, and 11 approved broader claims |
| Reconciliation state | 921 direct relationships and 11 broader claims | All 5,629 Q2 candidates decided, 0 pending |
| Published snapshots | 4 | Retrospective `2025-Q3`, `2025-Q4`, `2026-Q1`, and `2026-Q2` snapshots |
| Published quarterly reports | 4 | Q2 report generated from the immutable snapshot; merged and deployed 2026-12-16 |

Live health baseline on 2026-11-01:

```text
agents:    PASS — 0 errors, 0 warnings; 8 workflows checked
ingest:    PASS — 0 errors, 1,167 accepted warnings; 1,061 paper pages checked
integrate: PASS — 0 errors, 324 accepted warnings; 2,892 entries, 444 clusters; papers_not_in_any_yaml=335 against the later ingest frontier
metadata:  PASS — 0 errors, 8 accepted warnings; 1,455 active records checked
reconcile: PASS — 0 errors, 2 expected warnings; 2 published snapshots and finalized decisions remain intact
render:    PASS — 0 errors, 0 warnings; all 23 Q4 concept pairs and the field overview current
```

Integration warnings are non-blocking and primarily reflect accepted method-family outliers. The
bounded corrective reconciliation added exactly four inherited paper references across the
automatic-judge, multiattribute-disentanglement, semantic–acoustic-hierarchy, and
multidimensional-evaluation broader claims. The two remaining warnings reflect one retained
high-similarity rejection and 15 historical agent-proposed registry records that remain
non-authoritative.

---

## Quarterly progress

| Quarter | Ingest | Integrate | Reconcile | Render / report |
|---|---|---|---|---|
| Q3 2025 and earlier | Complete | Complete: 23 concepts, 2,226 entries | Complete: human-reviewed | Complete: field overview, snapshot, and Q3 report; 21/23 concept pairs |
| Q4 2025 | Complete: 173 eligible pages, 2 intentional Tier-2 exclusions; late StellarTTS `2607.19859` (ASRU) ingested 2026-11-15, awaiting catch-up integration | Complete: all affected concepts plus corrective late evidence, 2,892 entries | Complete: 3,946 decisions finalized; bounded corrective evidence refresh passes | Complete: 23/23 concept pairs, field overview, immutable snapshot, and Q4 report |
| Q1 2026 | Complete: 116 ingested, including one intentional unassigned paper | Complete: 453 memberships across 22 concepts | Finalized: 919 accepted, 4,395 rejected, 0 pending | Published: concept pairs, overview, snapshot, and report |
| Q2 2026 | Complete: 162 ingested records, including one dedup pointer; 0 accepted (13 moved to Q3 by the 2026-11-29 venue check) | Complete: 573 memberships across 23 concepts | Finalized: 1,266 accepted, 4,363 rejected, 0 pending | Complete: 23 concept pairs, field overview, immutable snapshot, and Q2 report; merged and deployed 2026-12-16 |
| Q4 2026 | In progress: arXiv fetched through 2026-12-23 (settled through 2026-12-12), venues to 2026-12-15; 169 ingested (14 moved from Q3, StateVC, 19 on 2026-12-20, 35 on 2026-12-21, 30 on 2026-12-23, 40 on 2026-12-24, 30 on 2026-12-24/25), 91 accepted and parsed (plus Q3 late addition `2609.26255`), 122 rejected; 4 late additions to closed quarters ingested 2026-12-19 (corrective integration queue) | Not started | Not started | Not started |
| Q3 2026 | Ingestion complete 2026-12-14; 381 ingested, 0 accepted, 241 rejected after the 2026-12-16 venue check moved 14 pages to Q4 (sweep finished with batches Q3-b53 to Q3-b73 on 2026-12-07 to 12-14); quarter close complete 2026-12-16 (venue check, citation-discovery refresh: 7 papers onboarded and ingested 2026-12-16) | Not started | Not started | Not started |

Quarter counts above are by canonical `published_date` as of 2026-11-26 (the 25 citation-discovery pages of 2026-11-24 date from 2014 to 2023 and are not counted in these quarter rows). Per-quarter ingest
status in `BACKLOG.md` (2026-09-27) predates the paper-date rule and is superseded by these counts.

## arXiv fetch coverage

Two dates per source (rules: `docs/fetch.md`, "arXiv fetch coverage"). The next fetch starts the day
after settled through.

| Source | Fetched through | Settled through | Unsettled days below settled through |
|---|---|---|---|
| cs.SD + eess.AS (`arxiv.py`) | 2026-12-23 (run 2026-12-26) | 2026-12-12 | none |
| cs.CL (`arxiv_oai.py`) | 2026-12-23 (run 2026-12-26) | 2026-12-12 | none |

Derivation from the runs (local `raw/fetch_log.jsonl`; tracked as `fetch` lines in `raw/pipeline_log.md` from 2026-12-26): 2026-08-23 run, window May 25 to Aug 23, settled to Aug 9;
2026-11-07 run, Aug 20 to Sep 30, settled to Sep 30; 2026-12-17 run, Oct 1 to Dec 15, settled to Dec 3;
2026-12-26 runs, Aug 10 to Aug 19 (Q3 recheck) and Dec 4 to Dec 23, settled to Dec 12. The
2026-12-26 runs found two papers announced after the window covering their submission date had run:
SceneTTS-Bench `2609.26255` (submitted Aug 13, a Q3 2026 late addition) and I, ERICA `2612.41148`
(submitted Dec 10, announced after the Dec 17 run). Next fetch: from 2026-12-13 (the Q4 closing
re-fetch; on or after 2027-01-14 it settles the whole quarter).

## Paper dates

Since 2026-10-04 `published_date` follows one rule: the conference date for peer-reviewed
proceedings, else the journal date, else the date of the arXiv version we fetched (`version_date`;
`preprint_date` keeps v1) (`docs/schemas/metadata.md#paper-dates`). All non-ingested records and
all ingested records published from 2026-01-01 are migrated (the latter on 2026-10-16, with their
paper pages). Ingested records from 2025 and earlier are deliberately left on legacy dates so the
frozen 2025 snapshot and claim YAML stay valid; the metadata health check reports them as legacy
warnings.

On 2026-10-26 rule 1 was applied to the published Interspeech 2026 proceedings (ISCA archive): 97
accepted or ingested 2026 records got `conference_date: 2026-09-27` and moved to Q3 (32 ingested pages
synced). Other conference-accepted arXiv records (ICASSP, ICML, ACL, ...) keep the arXiv date for now
by user decision; a one-pass migration is tracked in `BACKLOG.md`.

On 2026-11-01 the full Interspeech 2026 proceedings were fetched from the ISCA archive (203 records
past the keyword filter). 109 duplicated existing records and were marked `is_duplicate` with the
existing record canonical; the canonical records gained `source_ids.isca` and `doi`. Two Q2 pages
missed by the 2026-10-26 title match because they were retitled (`2603.05373`, `2604.16211`) were
re-dated to Q3.

On 2026-11-08 the single-owner migration path was implemented and the verified Q1 batch applied:
20 records gained authoritative peer-reviewed links and dates; 16 moved Q1→Q2, ASRU moved to Q4
2025, SLT moved to Q4 2024, and two AAAI papers stayed in Q1. Claim membership is the sole freeze
authority. Frozen records retain their summarized-version venue and canonical date while recording
the later publication separately. The broader venue backfill remains open in `BACKLOG.md`.


---

## Completed Q4 2025 content cycle

Canonical live audit as of 2026-09-26:

- 174 ingested, non-Tier-2 Q4 paper pages.
- 172 pages carry at least one canonical `related_concepts` assignment.
- 2 pages have no concept assignment and remain intentionally unassigned after audit.
- 2 Tier 2 pages are excluded from integration.
- 169 distinct Q4 papers appear in at least one applicable concept YAML.
- All 22 affected concepts are complete through Phase 2; `fine-tuning` had no Q4 candidate.
- The exact candidate-versus-YAML closure audit reports no missing or extra IDs in any concept.

Largest Q4 queues:

| Concept | Q4 candidates | Already present | Queue |
|---|---:|---:|---:|
| subjective-evaluation | 73 | 73 | 0 |
| evaluation-metrics | 61 | 61 | 0 |
| zero-shot-tts | 59 | 59 | 0 |
| neural-codec | 56 | 56 | 0 |
| spoken-language-model | 46 | 46 | 0 |
| speech-to-speech | 34 | 34 | 0 |
| autoregressive-codec-tts | 31 | 31 | 0 |
| multilingual-tts | 30 | 30 | 0 |
| self-supervised-speech | 30 | 30 | 0 |
| voice-conversion | 29 | 29 | 0 |
| flow-matching | 28 | 28 | 0 |
| emotion-synthesis | 24 | 24 | 0 |

`subjective-evaluation` is complete through Q4 Phase 2. Its remaining 61 concept warnings are
accepted architecture-unspecified evaluation, benchmark, dataset, and metric outliers rather than
missing synthesis work.

`evaluation-metrics` is complete through Q4 Phase 2. Its 20 remaining concept warnings are
accepted method-family outliers: 14 preserved Q3-and-earlier papers plus 6 Q4 architecture,
optimization, or robustness papers whose evaluation claims remain peripheral.

`zero-shot-tts` is complete through Q4 Phase 2. Its 24 remaining concept warnings are intentional
method-family outliers: 16 preserved Q3-and-earlier papers plus 8 Q4 architecture, evaluation,
optimization, or dataset papers whose zero-shot evidence is peripheral to the nine method families.
`neural-codec` is complete through Q4 Phase 2. Its 21 concept warnings are intentional
method-family outliers: 12 preserved Q3-and-earlier papers plus 9 Q4 evaluation, benchmark,
dialogue-context, or peripheral-use papers. The exact live Q4 audit closes at 56/56.

`spoken-language-model` is complete through Q4 Phase 2 at 46/46 live Q4 candidates. Its 39
concept warnings are intentional method-family outliers: 28 preserved Q3-and-earlier survey,
benchmark, dataset, or evaluation papers plus 11 Q4 architecture-unspecified papers. The synthesis
contains 18 strongly supported clusters and 7 method families.

`speech-to-speech` is complete through Q4 Phase 2 at 34/34 live candidates, superseding the
35-paper planning estimate. Its 94-paper graph contains 19 claim clusters and 7 method families;
24/34 Q4 papers have family assignments, and the 28 concept warnings are intentional benchmark,
evaluation, survey, or peripheral-task outliers. All 33 Q4 papers carrying high- or
medium-relevance claims map to at least one cluster.

`autoregressive-codec-tts` is complete through Q4 Phase 2 at 31/31 live candidates, superseding
the 33-candidate planning baseline. Its 196-paper graph contains 19 claim clusters and 14 method
families; 30/31 Q4 papers have family assignments, with one architecture-unspecified survey as an
intentional outlier. All 31 Q4 papers carrying high- or medium-relevance claims map to at least one
cluster.

`multilingual-tts` is complete through Q4 Phase 2 at 30/30 eligible candidates, superseding the
31-candidate dashboard estimate; one additional paper is Tier 2 and excluded. Its 105-paper graph
contains 19 strongly supported claim clusters and seven method families. 28/30 Q4 papers have
family assignments, with two architecture-unspecified orchestration and text-normalization
outliers. All 26 Q4 papers carrying high- or medium-relevance claims map to at least one cluster.

`self-supervised-speech` is complete through Q4 Phase 2 at 30/30 eligible candidates; one Tier 2
paper is excluded. Its 176-paper graph contains 17 clusters (14 strongly supported, two contested,
and one emerging) and seven method families. All 30 Q4 papers have reciprocal family assignments,
and all 24 carrying high- or medium-relevance claims map to at least one cluster. Low-resource
transfer advanced from emerging to strongly supported. The 19 concept warnings are preserved
pre-Q4 architecture-unspecified or peripheral outliers.

`voice-conversion` is complete through Q4 Phase 2 at 29/29 eligible candidates. Its 116-paper graph
contains 19 clusters (17 strongly supported, one contested, and one emerging) and seven method
families. 24/29 Q4 papers have reciprocal family assignments; the five remaining shared-task,
benchmark, dataset, phonation, and survey papers are intentional outliers. All 28 Q4 papers with
high- or medium-relevance claims map to at least one cluster. Q4 added clusters for reference-free
generated speaker identities and synthetic parallel supervision, while non-parallel training and
privacy-oriented conversion advanced to strongly supported.

`flow-matching` is complete through Q4 Phase 2 at 28/28 eligible candidates, superseding the
30-candidate dashboard estimate; no Tier 2 papers were excluded. Its 125-paper graph contains 35
clusters (16 strongly supported, one contested, and 18 emerging) and seven method families. 27/28
Q4 papers have reciprocal family assignments, with one architecture-spanning controllable-TTS
survey retained as an intentional outlier. All 25 Q4 papers with high- or medium-relevance concept
roles map to at least one cluster. Q4 added a strongly supported cluster for causal and chunked
streaming flow matching and promoted seven clusters covering NAR efficiency, RL alignment, codec
refinement, auxiliary attributes, cross-lingual transfer, robustness, and training-time alignment.

`emotion-synthesis` is complete through Q4 Phase 2 at 24/24 eligible candidates, with no Tier 2
exclusions. Its 97-paper graph retains 17 clusters (16 strongly supported and one emerging) and
seven method families. 19/24 Q4 papers have reciprocal family assignments; five evaluation,
dataset, dialogue-benchmark, or survey records are intentional outliers. All 23 Q4 papers with
high- or medium-relevance concept roles map to at least one cluster. Multimodal affect context and
data/taxonomy limitations advanced to strongly supported, and the preference-optimization
reassessment was retired after independent reward-hacking and human-evaluation evidence satisfied
its trigger.

`gan-vocoder` is complete through Q4 Phase 2 at 21/21 eligible candidates, with no Tier 2
exclusions. Its 81-paper graph contains 18 clusters (16 strongly supported and two emerging) and
seven method families. 18/21 Q4 papers have reciprocal family assignments; three peripheral G2P,
voice-quality-control, and endangered-language TTS records are intentional outliers. All 18 Q4
papers with high- or medium-relevance concept roles map to at least one cluster. Q4 added a
strongly supported cluster for frequency-structured representations and promoted causal streaming,
GAN-training stabilization, and objective-metric misranking to strongly supported.

`prosody-control` is complete through Q4 Phase 2 at 21/21 eligible candidates, with no Q4 Tier 2
exclusions. Its 115-paper graph contains 19 clusters (18 strongly
supported and one emerging) and 15 method families. 20/21 Q4 papers have reciprocal family
assignments; the architecture-spanning controllable-TTS survey is an intentional outlier. All 20
Q4 papers with high- or medium-relevance concept roles map to at least one cluster. Q4 added a
strongly supported cluster for cross-attribute interference and an emerging cluster and method
family for reward-optimized prosody control. Diversity–naturalness trade-offs, targeted expressive
data, metric disagreement, and structured control plans advanced to strongly supported.

`streaming-tts` is complete through Q4 Phase 2 at 21/21 eligible candidates, with no Q4 Tier 2
exclusions. Its 75-paper graph contains 19 strongly supported clusters and five method families;
all 21 Q4 papers have reciprocal family assignments. All Q4 contributors also carry high- or
medium-relevance concept roles and map to at least one cluster. Q4 added strongly supported
clusters for concurrent reasoning during listening and migrating end-to-end latency bottlenecks,
while chunk-size trade-offs, shared streaming/offline modes, speech-reasoning gaps, and
interaction-aware evaluation advanced to strongly supported.

`rlhf-speech` is complete through Q4 Phase 2 at 20/20 eligible candidates, with no Q4 Tier 2
exclusions. Its 49-paper graph contains 22 clusters (15 strongly supported, six emerging, and one
contested) and six method families. 19/20 Q4 papers have reciprocal family assignments; the
interaction-corpus paper is an intentional infrastructure outlier. All 19 Q4 papers with high- or
medium-relevance concept roles map to at least one cluster. Q4 added strongly supported clusters
for localized token-level alignment and reward-model brittleness, promoted four existing clusters,
and made the claim that RL-trained reward models outperform supervised training contested.

`speaker-adaptation` is complete through Q4 Phase 2 at 19/19 eligible candidates; one historical
Tier 2 paper is excluded. Its 98-paper graph contains 19 clusters (17 strongly supported and two
emerging) and seven method families. 17/19 Q4 papers have reciprocal family assignments; the
architecture-unspecified shared-task overview and dataset paper are intentional outliers. All 19
Q4 papers with high- or medium-relevance claims map to at least one cluster. Q4 added a strongly
supported cluster for generated or cross-modally inferred speaker identities and an emerging
cluster for location-aware speaker supervision, while codec-prompted in-context cloning advanced
to strongly supported.

`disentanglement` is complete through Q4 Phase 2 at 16/16 eligible candidates, with no Tier 2
exclusions. Its 116-paper graph contains 19 clusters (15 strongly supported, two contested, and two
emerging) and ten method families. All 16 Q4 papers have reciprocal family assignments and map to
at least one cluster. Q4 added strongly supported clusters for architectural stream separation and
cross-source compositional evaluation, promoted incomplete SSL disentanglement to strongly
supported, and retired the mutual-information and prompt-leakage reassessment items after their
triggers were satisfied. The 16 concept warnings are preserved pre-Q4 family outliers.

`instruction-conditioned-tts` is complete through Q4 Phase 2 at 13/13 eligible candidates; five
historical Tier 2 papers are excluded. Its 57-paper graph contains 17 clusters (ten strongly
supported, five emerging, and two contested) and nine method families. All 13 Q4 papers have
reciprocal family assignments and map to at least one cluster. Q4 added a guidance-based control
family and strongly supported clusters for guidance-strength trade-offs and underconstrained
text-only voice control. Stronger-interpreter benefits changed to contested, and the direct-prompt
family reassessment was retired. Two preserved pre-Q4 family outliers remain.

`diffusion-tts` is complete through Q4 Phase 2 at 11/11 eligible candidates, with no Tier 2
exclusions. Its 57-paper graph contains 17 clusters (15 strongly supported and two emerging) and
seven method families. Nine Q4 papers have reciprocal family assignments; the peripheral G2P/TTS
deployment paper and architecture-spanning survey are intentional outliers. All ten Q4 papers with
high- or medium-relevance concept roles map to at least one cluster. Q4 added emerging clusters for
masked discrete diffusion with length control and for structured-surrogate or phase-corrected
diffusion vocoders. Seven family-coverage warnings remain, five from before Q4.

`singing` is complete through Q4 Phase 2 at 10/10 eligible candidates, with no Tier 2 exclusions.
Its 20-paper graph contains 23 clusters (three strongly supported and 20 emerging) and five method
families. Eight Q4 papers have reciprocal family assignments; the generative-feedback evaluator
and field survey are intentional outliers. All ten Q4 papers map to at least one cluster. Q4 added
six emerging directions covering annotation-light alignment, factorized low-resource and
out-of-distribution timbre transfer, real-world conversion robustness, RL post-training,
harmonic-aware vocoding, and data-scale constraints.

`transformer-enc-dec-tts` is complete through Q4 Phase 2 at 5/5 eligible candidates, with no Tier 2
exclusions. Its 33-paper graph contains 19 clusters (six strongly supported and 13 emerging) and
seven method families. All five Q4 papers have reciprocal family memberships and cluster coverage.
Adversarial restoration of acoustic detail advanced to strongly supported, and Q4 added a
strongly supported data-curation cluster plus an emerging spontaneous-speech segmentation cluster.
One preserved pre-Q4 family outlier remains.

Q4 concept integration, reconciliation, rendering, snapshot, and reporting are complete. Active
work has moved to the Q3 2026 ingestion frontier.

---

## Q2 2026 ingestion frontier

Fetch and filter are complete for April-June 2026 across arXiv cs.SD/eess.AS/cs.CL and the
available ACL Anthology 2026 material.

| Status | Count |
|---|---:|
| Ingested | 175 |
| Accepted, held | 0 |
| Awaiting human triage | 0 |
| Rejected | 62 |

The Q2 sweep closed on 2026-10-31 with the tenth round (18 papers; counts by canonical
`published_date`). The two records held by user decision, `2606.12940` (ICML 2026) and `2606.13006` (IJCAI
2026), were re-dated to Q3 by the peer-reviewed-version rule and ingested on 2026-11-15. On 2026-10-31 `2606.17126` was re-dated
to its IEEE TASLP Date of Publication (2026-06-19, stays Q2) and ingested as a journal page, and the
ISCSLP challenge proposal `2606.21933` was rejected. The Q4 2025 stragglers PACC `2605.18001` and
`2605.25504` are now included in the completed Q4 integration. ICASSP, ASRU, and SLT remain
fetch-coverage gaps; Interspeech 2026 was fetched from ISCA with dedup on 2026-11-01. The ingest procedure is
`docs/ingest-protocol.md`; quarter-specific state is in `Q4_2026_INGESTION_SESSIONS.md`.

---

## Repository and setup state

- Infrastructure and content repositories: `main` and `work/ingest` in sync at the 2026-11-26
  Q3 sweep wrap-up (see `git log`). Content `main` carries Q3 sweep batches 1-14, A-F, G-I, J-M,
  Q3-A to Q3-D and Q3-b32 to Q3-b35 (159 pages since 2026-11-11, incl. Vagdhenu and StellarTTS) and the 25
  citation-discovery pages of 2026-11-24.
- Ingest sessions write to the content-ingest worktree:

```bash
export SPEECH_WIKI_CONTENT_DIR=/Users/sribeiro/Documents/Coding/speech-generation-wiki/speech-generation-wiki-content-ingest
```

  Integration sessions use the `speech-generation-wiki-content-integrate` worktree instead.

Do not write through the infra repository's `wiki/` submodule.

---

## Infrastructure summary

Available fetchers cover arXiv, ACL Anthology, ISCA/Interspeech, and OpenReview. The pipeline
health suite currently implements agent, ingest, integrate, render, and reconciliation checks.
Planned work includes fetch, parse, and corpus modules; generated reporting; computed static
counts; and hook integration. See `BACKLOG.md` for the authoritative task list.
