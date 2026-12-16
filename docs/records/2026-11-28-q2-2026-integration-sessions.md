# Q2 2026 Integration Session

- **Opened:** 2026-11-28
- **Status:** Closed. Integration, reconciliation, snapshot, rendering, quarterly reporting, merge, and deployment are complete.
- **Evidence window:** April 1 through June 30, 2026, inclusive, by canonical `published_date`.
- **Snapshot baseline cutoff:** March 31, 2026.

This record tracks the second-quarter integration of speech-generation evidence after the published
Q1 release. Use the [integration protocol](../integration-protocol.md) for each stage and the
[archived Q1 log](2026-11-08-q1-2026-integration-sessions.md) for the previous cycle's decisions.

## Starting scope

A read-only manifest preview against content `cc9ca89` and infrastructure `1ce79a5` reported
no manifest validation errors. These counts describe the checked revisions. Recompute them in
the reused integration worktrees after the date audit.

| Measure | Preview |
|---|---:|
| Eligible paper pages | 174 |
| Pages with canonical concept assignments | 172 |
| Intentionally unassigned pages | 2 |
| Metadata records pointing to an earlier canonical page | 1 |
| Affected concepts | 23 |
| Candidate memberships | 623 |
| Memberships already present | 0 |
| Phase 1 queue | 623 |

The unassigned pages are Saar-Voice (`2604.11803`) and the global prosodic embedding study
(`2606.14004`). Their empty concept assignments were accepted during ingestion. The ICLR record
`iclr-2026-kYkfCs4ZAH` points to the Q4 2025 page `2510.00981` and contributes no Q2
membership. See the [Q2 ingestion archive](2026-11-01-q2-2026-ingestion-sessions.md).

## Frozen manifest

- Manifest: `docs/records/2026-11-29-q2-2026-integration-manifest.json`
- File SHA-256: `12a484a718ee36407b06682878b31a87213a0e793335634801fa4d07cabc3789`
- Embedded canonical digest: `d8479b22bb013f8affd5a9f8ce65ee0aa9a1d5502f52039e2da59f5a5a958c6f`
- Infrastructure boundary: `570e743bc6a133f8e52470ab39d793ba645f3ab5`
- Content boundary: `b020a35bf9f8202d9e111eb919cec51ff851df6e`
- Evidence cutoff: 2026-06-30

| Measure | Frozen value |
|---|---:|
| Eligible paper pages | 161 |
| Pages with canonical concept assignments | 159 |
| Intentionally unassigned pages | 2 |
| Excluded active duplicate pointer | 1 |
| Affected concepts | 23 |
| Candidate memberships | 573 |
| Memberships already present | 0 |
| Phase 1 queue | 573 |
| Validation errors | 0 |

The two intentional unassigned pages and the excluded ICLR pointer are unchanged from the preview.
The date audit moved 13 unfrozen pages from Q2 to Q3 and verified the Q2 venue dates retained in
the manifest. `2605.16026` remains in Q2 because its arXiv comment refers to the earlier S2ST-Omni
paper's ACL acceptance, not to this TASLP submission. The quarter-close evidence is recorded in
`docs/records/2026-11-29-q2-venue-check.yaml`.

### Approved concept order

1. `subjective-evaluation` — 77
2. `evaluation-metrics` — 53
3. `zero-shot-tts` — 51
4. `flow-matching` — 48
5. `spoken-language-model` — 39
6. `autoregressive-codec-tts` — 36
7. `neural-codec` — 34
8. `speech-to-speech` — 27
9. `self-supervised-speech` — 26
10. `gan-vocoder` — 25
11. `multilingual-tts` — 22
12. `emotion-synthesis` — 20
13. `rlhf-speech` — 20
14. `prosody-control` — 18
15. `diffusion-tts` — 12
16. `voice-conversion` — 12
17. `disentanglement` — 11
18. `transformer-enc-dec-tts` — 11
19. `instruction-conditioned-tts` — 10
20. `streaming-tts` — 10
21. `speaker-adaptation` — 5
22. `singing` — 4
23. `fine-tuning` — 2

Within each concept, the manifest queue is ordered by canonical `published_date` and then stable
paper ID. Phase 1 follows this order in batches of at most 20.

### Reproduction command

```bash
../speech-generation-wiki-infra/.venv/bin/python scripts/freeze_integration_manifest.py \
  --wiki-dir /Users/sribeiro/Documents/Coding/speech-generation-wiki/speech-generation-wiki-content-q1-integrate \
  --quarter 2026-Q2 \
  --start 2026-04-01 \
  --end 2026-06-30 \
  --infra-commit 570e743bc6a133f8e52470ab39d793ba645f3ab5 \
  --content-commit b020a35bf9f8202d9e111eb919cec51ff851df6e \
  --output docs/records/2026-11-29-q2-2026-integration-manifest.json
```

## Preflight and first batch

1. Reuse `speech-generation-wiki-content-q1-integrate` and
   `speech-generation-wiki-infra-q1-integrate`. When Q2 preflight begins, check that both are
   clean, start Q2 branches from the current released main commits in those directories, and
   record both starting commits. Resolve the content checkout explicitly for validation.
2. Audit canonical dates, verified later versions, catalog entries, duplicate pointers, and
   concept assignments. Use the claim-membership freeze rule for papers already integrated.
   Coordinate any paper or metadata corrections with ingestion so each change is made once.
3. Run the full health suite and generate the Q2 manifest twice to confirm it is reproducible.
   Record the frozen manifest path, digest, counts, and approved concept order here.
4. Begin Phase 1 in oldest-first batches of up to 20 papers per concept. Run Phase 2 when each
   concept's Phase 1 queue closes. Record batch IDs, counts, validation, and the next step in this
   session log.
5. After both phases close, follow the Q1 review protocol for cross-concept reconciliation,
   rendering, snapshot, report, and release.

## Session log

### 2026-11-28

Opened the Q2 record and verified the provisional queue against released Q1 content. The next
session will reuse the existing integration worktrees for the canonical-date audit and manifest.

### 2026-11-29

Fast-forwarded the ingestion quarter-close checkpoints (`570e743` infrastructure, `b020a35`
content) into the clean Q2 integration worktrees. The full health suite passed against the explicit
content checkout with zero errors: agents 0 warnings; ingest 1,167 warnings across 1,251 pages;
integrate 366 warnings across 3,345 entries and 464 clusters; metadata 13 warnings across 1,485
active records; reconcile 2 warnings across 658 relationships and 11 broader claims; render 0
warnings across all 23 concept pairs. The warnings are the accepted historical baseline.

Generated the manifest twice from the corrected boundary. The files were byte-identical, with the
file and embedded digests recorded above. Froze 161 eligible pages and 573 Phase 1 memberships
across all 23 concepts. No claim YAML was changed during preflight. Next: begin the first
oldest-first `subjective-evaluation` batch (20 of 77 memberships).

#### `subjective-evaluation`

Completed Phase 1 in four oldest-first manifest batches and validated the concept after every
batch. All 77 queued pages were structured: 358 claims, zero legacy entries, zero empty claim
sets, and zero missing claim sources. Relevance was 29 high, 45 medium, and 3 low. Each batch
passed Phase 1 health with zero errors and zero warnings.

1. Batch 1 (20): `2026.propor-1.81`, `2603.24116`, `2409.18512`, `2604.16456`,
   `2604.08363`, `2604.08709`, `2605.27376`, `2604.17958`, `2604.12456`, `2604.20842`,
   `2604.22225`, `iclr-2026-0oXyMbPMtP`, `iclr-2026-5o0ZvYzh6B`,
   `iclr-2026-CcmDDh070o`, `iclr-2026-F7GmbfyVg9`, `iclr-2026-FihSkzyxdv`,
   `iclr-2026-I9ED9VWZq6`, `iclr-2026-JbLmIoWwDC`, `iclr-2026-MFrJ3NzA5H`,
   `iclr-2026-Pv5l6cvfno`.
2. Batch 2 (20): `iclr-2026-Tf4Lfw85lS`, `iclr-2026-U4GXPqm3Va`,
   `iclr-2026-eLsEjjFODE`, `iclr-2026-l5re5ppqrX`, `iclr-2026-uGai5lYHlV`,
   `2026.dialres-1.18`, `2026.lrec-1.375`, `2026.lrec-1.465`, `2026.lrec-1.48`,
   `2026.lrec-1.771`, `2026.lrec-1.859`, `2407.15828`, `2601.03892`, `2601.14472`,
   `2601.21886`, `2602.02591`, `2602.04160`, `2602.05207`, `2602.05443`, `2602.17157`.
3. Batch 3 (20): `2602.18104`, `2605.12310`, `2605.25506`, `2605.02496`, `2604.27607`,
   `2605.05611`, `2605.09386`, `2605.16964`, `2601.03170`, `2605.26812`, `2606.01905`,
   `2605.20830`, `2605.26136`, `2605.25930`, `2605.25669`, `2605.27258`, `2605.29859`,
   `2606.00851`, `2026.swisstext-1.7`, `2606.03241`.
4. Batch 4 (17): `2603.14267`, `2604.15923`, `2606.05852`, `2606.05889`, `2606.06928`,
   `2606.07397`, `2606.09019`, `2606.09295`, `2606.09553`, `2606.14922`, `2604.19055`,
   `2606.09098`, `2606.16668`, `2606.17126`, `2606.25529`, `2606.26618`, `2606.28249`.

Phase 2 updated all 18 existing claim clusters and all 7 method families. It added 124 Q2 family
memberships, two open questions, and one Q2 trend note; no cluster was created, promoted, or moved
to contested status, and no reassessment was due. All 77 Q2 papers with high- or medium-relevance
claims have cluster coverage, and the reciprocal family audit found zero mismatches. Twelve Q2
papers intentionally remain outside an architecture family because their pages do not establish
one: `2604.16456`, `2604.17958`, `2604.20842`, `iclr-2026-Pv5l6cvfno`,
`iclr-2026-l5re5ppqrX`, `iclr-2026-uGai5lYHlV`, `2026.dialres-1.18`, `2601.21886`,
`2605.26136`, `2606.03241`, `2606.07397`, and `2606.25529`. Phase 2 health passed with zero
errors and 86 accepted empty-family warnings: 74 historical and these 12 Q2 entries. The synthesis
summary was appended to the ignored local Phase 2 summary file.

Next: integrate `evaluation-metrics` (53 memberships) in three Phase 1 batches, then run Phase 2.

#### `evaluation-metrics`

Completed Phase 1 in three oldest-first manifest batches and validated the concept after every
batch. All 53 queued pages used the structured claim format and contributed 247 claims. Ten claims
from `2601.13835` and `2606.19453` lacked section citations and were retained with
`source: not specified`, as required. Paper relevance was 36 high, 16 medium, and 1 low. Each
batch passed Phase 1 health with zero errors and zero warnings.

1. Batch 1 (20): `2026.propor-1.81`, `2603.24116`, `2603.19798`, `2604.03279`, `2604.06356`,
   `2604.16456`, `2604.16056`, `2604.16287`, `2604.14548`, `2604.17958`, `2605.00861`,
   `2604.20842`, `2604.21406`, `2604.22225`, `iclr-2026-CcmDDh070o`,
   `iclr-2026-FihSkzyxdv`, `iclr-2026-GNo1qMqgPD`, `iclr-2026-I9ED9VWZq6`,
   `iclr-2026-Pv5l6cvfno`, `iclr-2026-U4GXPqm3Va`.
2. Batch 2 (20): `iclr-2026-l5re5ppqrX`, `iclr-2026-uGai5lYHlV`, `2604.25476`,
   `2026.lrec-1.375`, `2026.lrec-1.48`, `2026.lrec-1.771`, `2605.00777`, `2601.13835`,
   `2601.16618`, `2601.21886`, `2602.05770`, `2604.06327`, `2605.05611`, `2603.22267`,
   `2605.20830`, `2603.14035`, `2604.07467`, `2605.26978`, `2605.27984`, `2605.29209`.
3. Batch 3 (13): `2605.30792`, `2026.nlpaics-1.18`, `2026.swisstext-1.7`, `2606.03241`,
   `2606.05852`, `2606.07397`, `2606.09553`, `2606.18323`, `2606.19453`, `2606.24714`,
   `2606.25369`, `2606.25529`, `2606.31055`.

Phase 2 mapped 200 high- or medium-relevance claims into 23 existing clusters and updated 15 of
the 17 existing method families with 182 Q2 memberships. It created or promoted no clusters and
changed no cluster to contested. All 52 Q2 papers containing high- or medium-relevance claims have
cluster coverage; `2604.07467` contains only low-relevance claims and therefore does not enter a
cluster. Family reciprocity has zero mismatches. `2026.nlpaics-1.18` intentionally remains outside
a method family because its handcrafted perturbation analysis does not match an established
family. The distributional-distance family reached five papers through `iclr-2026-uGai5lYHlV`,
firing and removing its reassessment item; the other five reassessments remain open. Phase 2 health
passed with zero errors and 22 accepted empty-family warnings: 21 historical and the one Q2
outlier. The synthesis summary was appended to the ignored local Phase 2 summary file.

Next: integrate `zero-shot-tts` (51 memberships) in three Phase 1 batches, then run Phase 2.

#### `zero-shot-tts`

Completed Phase 1 in three oldest-first manifest batches and validated the concept after every
batch. The 51 queued pages contributed 245 claims: 50 pages used structured claims and
`2604.01760` used the legacy format. Five claims from `2602.00594` lacked section citations and
were retained with `source: not specified`. Paper relevance was 20 high, 27 medium, and 4 low.
Each batch passed Phase 1 health with zero errors and zero warnings.

1. Batch 1 (20): `2604.01760`, `2409.18512`, `2604.08709`, `2604.16056`, `2604.15804`,
   `2604.12456`, `2604.21164`, `iclr-2026-0oXyMbPMtP`, `iclr-2026-F7GmbfyVg9`,
   `iclr-2026-FihSkzyxdv`, `iclr-2026-I9ED9VWZq6`, `iclr-2026-JbLmIoWwDC`,
   `iclr-2026-MFrJ3NzA5H`, `iclr-2026-eLsEjjFODE`, `iclr-2026-llMfmDtWka`, `2604.25441`,
   `2604.27393`, `2026.lrec-1.48`, `2602.02591`, `2602.04160`.
2. Batch 2 (20): `2602.05207`, `2602.05770`, `2602.18104`, `2605.17085`, `2602.00594`,
   `2604.27607`, `2605.06407`, `2605.05611`, `2605.09386`, `2605.10084`, `2605.16964`,
   `2601.03170`, `2605.20830`, `2605.25962`, `2605.25930`, `2605.27258`, `2605.29859`,
   `2605.30993`, `2605.31530`, `2606.03455`.
3. Batch 3 (11): `2603.14267`, `2606.05852`, `2606.05889`, `2606.06928`, `2606.09019`,
   `2606.09048`, `2606.09234`, `2604.19055`, `2606.25369`, `2606.24320`, `2606.25672`.

Phase 2 mapped 142 high- or medium-relevance claims into all 21 existing clusters and updated all
9 method families with 113 Q2 memberships. It created or promoted no clusters and changed no
cluster to contested. All 50 Q2 papers containing high- or medium-relevance claims have cluster
coverage; `iclr-2026-JbLmIoWwDC` contains only low-relevance codec claims and therefore does not
enter a cluster. Every Q2 paper has method-family coverage, and family reciprocity has zero
mismatches. There was no reassessment queue. Phase 2 health passed with zero errors and 24
historical empty-family warnings; Q2 added none. The synthesis summary was appended to the ignored
local Phase 2 summary file.

Next: integrate `flow-matching` (48 memberships) in three Phase 1 batches, then run Phase 2.

#### `flow-matching` — Phase 1 batch 1

Completed the first oldest-first batch of 20 memberships. All 20 pages used structured claims and
contributed 89 claims with no missing sources. Paper relevance was 2 high, 10 medium, and 8 low.
Phase 1 health passed with zero errors and zero warnings after correcting the inserted block's YAML
indentation before validation.

Batch 1 IDs: `2026.propor-1.81`, `2603.24116`, `2604.12383`, `2604.16056`, `2604.21164`,
`iclr-2026-17DNmdQ9aU`, `iclr-2026-JbLmIoWwDC`, `iclr-2026-MFrJ3NzA5H`,
`iclr-2026-h5AiVx0Aiv`, `iclr-2026-llMfmDtWka`, `2026.lrec-1.48`, `2026.lrec-1.771`,
`2604.13288`, `2602.04160`, `2602.05207`, `2602.05770`, `2602.18104`, `2605.12310`,
`2605.02496`, `2604.27607`.

Next: process flow-matching Phase 1 batch 2 (20 memberships), beginning with `2605.06407`.

Completed Phase 1 batches 2 and 3, closing the 48-paper queue. Across all three batches, the
concept received 223 structured claims with no missing sources. Paper relevance was 8 high,
17 medium, and 23 low. Every batch passed Phase 1 health with zero errors and zero warnings.

2. Batch 2 (20): `2605.06407`, `2605.05611`, `2605.09386`, `2605.10084`, `2605.26812`,
   `2605.20830`, `2601.18094`, `2605.23859`, `2605.25962`, `2605.25930`, `2605.25669`,
   `2605.29209`, `2605.30993`, `2605.31521`, `2605.31530`, `2606.03455`, `2603.14267`,
   `2606.05852`, `2606.06928`, `2606.09048`.
3. Batch 3 (8): `2606.09234`, `2606.09553`, `2604.19055`, `2606.09098`, `2606.25369`,
   `2606.26618`, `2606.25672`, `2608.26146`.

Phase 2 mapped 66 high- or medium-relevance claims into 20 existing clusters and updated 6 of the
7 method families with 59 Q2 memberships. It created or promoted no clusters and changed no
cluster to contested. All 30 Q2 papers containing high- or medium-relevance claims have cluster
coverage. The discrete-flow reassessment fired after independent Q2 discrete-state evidence and
was removed; the continuous-AR flow-head reassessment remains open. Family reciprocity has zero
mismatches. Three Q2 papers intentionally remain outside established families: `2604.16056` is a
hybrid latent editor, while `2606.06928` and `2606.26618` use continuous autoregressive diffusion
architectures rather than flow-matching families. Phase 2 health passed with zero errors and nine
empty-family warnings: six historical and these three Q2 entries. The synthesis summary was
appended to the ignored local Phase 2 summary file.

Next: integrate `spoken-language-model` (39 memberships) in two Phase 1 batches, then run Phase 2.

#### `spoken-language-model`

Completed Phase 1 in two oldest-first manifest batches and validated the concept after each batch.
The 39 queued pages used structured claims and contributed 188 claims. Ten claims from
`2602.00594` and `2606.19453` lacked section citations and were retained with
`source: not specified`, as required. Paper relevance was 26 high, 10 medium, and 3 low. Both
batches passed Phase 1 health with zero errors and zero warnings.

1. Batch 1 (20): `2604.06356`, `2604.16456`, `2604.10065`, `2604.11424`, `2604.14548`,
   `2604.15804`, `2604.21406`, `iclr-2026-17DNmdQ9aU`, `iclr-2026-5o0ZvYzh6B`,
   `iclr-2026-CcmDDh070o`, `iclr-2026-GNo1qMqgPD`, `iclr-2026-I9ED9VWZq6`,
   `iclr-2026-MFrJ3NzA5H`, `iclr-2026-Pv5l6cvfno`, `iclr-2026-h5AiVx0Aiv`,
   `iclr-2026-l5re5ppqrX`, `iclr-2026-wbttgzp7MT`, `2604.27393`, `2407.15828`, `2412.17048`.
2. Batch 2 (19): `2601.16618`, `2601.19781`, `2602.00594`, `2605.05927`, `2605.10199`,
   `2603.22267`, `2605.16026`, `2605.20946`, `2605.27190`, `2605.27984`, `2605.29209`,
   `2605.31521`, `2606.00851`, `2606.03241`, `2606.06559`, `2606.14528`, `2606.19453`,
   `2606.25529`, `2606.30944`.

Phase 2 mapped 147 high- or medium-relevance claims into 18 existing clusters and updated 8 of
the 9 method families with 60 Q2 memberships. It created or promoted no clusters and changed no
cluster to contested. All 39 Q2 papers have cluster coverage, and family reciprocity has zero
mismatches. Seven Q2 evaluation or comparative papers intentionally remain outside method
families because they do not instantiate a specific architecture: `2604.14548`,
`iclr-2026-GNo1qMqgPD`, `iclr-2026-Pv5l6cvfno`, `iclr-2026-l5re5ppqrX`, `2605.27984`,
`2606.03241`, and `2606.25529`. The full-duplex family-boundary reassessment remains open because
Q2 comparisons do not establish a consistent matched advantage for modular or unified control.
Phase 2 health passed with zero errors and 55 empty-family warnings: 48 historical and the seven
Q2 outliers. The synthesis summary was appended to the ignored local Phase 2 summary file.

Next: integrate `autoregressive-codec-tts` (36 memberships) in two Phase 1 batches, then run
Phase 2.

#### `autoregressive-codec-tts`

Completed Phase 1 in two oldest-first manifest batches and validated the concept after each batch.
The 36 queued pages contributed 171 claims with no missing sources. Thirty-four pages used
structured claims; `2604.01760` and `2604.12438` used the legacy format. Paper relevance was
7 high, 18 medium, and 11 low. Both batches passed Phase 1 health with zero errors and zero
warnings.

1. Batch 1 (20): `2604.01760`, `2409.18512`, `2604.08363`, `2604.08709`, `2605.27376`,
   `2604.11424`, `2604.12438`, `2604.15804`, `iclr-2026-17DNmdQ9aU`,
   `iclr-2026-5o0ZvYzh6B`, `iclr-2026-F7GmbfyVg9`, `iclr-2026-FihSkzyxdv`,
   `iclr-2026-JbLmIoWwDC`, `iclr-2026-MFrJ3NzA5H`, `iclr-2026-h5AiVx0Aiv`,
   `iclr-2026-llMfmDtWka`, `2604.19330`, `2026.lrec-1.184`, `2604.13288`, `2605.02496`.
2. Batch 2 (16): `2604.27607`, `2605.27258`, `2605.31521`, `2026.swisstext-1.7`,
   `2606.04418`, `2606.05889`, `2606.06559`, `2606.09019`, `2606.09234`, `2606.10029`,
   `2606.18323`, `2606.05367`, `2606.25369`, `2606.24320`, `2606.28249`, `2606.30944`.

Phase 2 mapped 69 high- or medium-relevance claims from 31 eligible papers into 19 existing
clusters and updated 13 of the 14 method families with 103 Q2 memberships. It created or promoted
no clusters and changed no cluster to contested. All eligible Q2 papers have cluster coverage,
and family reciprocity has zero mismatches. `2409.18512` and `2026.swisstext-1.7` intentionally
remain outside method families because they evaluate prompt selection or dialect conditioning
rather than instantiate a distinct architecture. All six reassessment triggers were checked and
remain open: Q2 does not supply the required matched comparisons or stable subfamily thresholds.
Phase 2 health passed with zero errors and three empty-family warnings: one historical and the two
Q2 outliers. The synthesis summary was appended to the ignored local Phase 2 summary file.

Next: integrate `neural-codec` (34 memberships) in two Phase 1 batches, then run Phase 2.

#### `neural-codec`

Completed Phase 1 in two oldest-first manifest batches and validated the concept after each batch.
The 34 queued pages contributed 161 claims. Thirty-one pages used structured claims;
`2604.01760`, `2604.12438`, and `2412.17048` used the legacy format. Five claims from
`2602.00594` lacked section citations and were retained with `source: not specified`, as required.
Paper relevance was 12 high, 20 medium, and 2 low. Both batches passed Phase 1 health with zero
errors and zero warnings.

1. Batch 1 (20): `2604.01760`, `2604.12383`, `2604.12438`, `2604.12456`,
   `iclr-2026-17DNmdQ9aU`, `iclr-2026-FihSkzyxdv`, `iclr-2026-JbLmIoWwDC`,
   `iclr-2026-MFrJ3NzA5H`, `iclr-2026-llMfmDtWka`, `2604.19330`, `2026.lrec-1.184`,
   `2412.17048`, `2601.19781`, `2601.20094`, `2605.17085`, `2602.00594`, `2605.06407`,
   `2605.09386`, `2605.10084`, `2605.11192`.
2. Batch 2 (14): `2605.16964`, `2605.19541`, `2605.26812`, `2605.23373`, `2603.14035`,
   `2604.07467`, `2605.25669`, `2605.29209`, `2605.30993`, `2605.31521`, `2603.14267`,
   `2606.04418`, `2606.06928`, `2606.09234`.

Phase 2 mapped 122 high- or medium-relevance claims from 33 eligible papers into 15 existing
clusters and updated all 7 method families with 77 Q2 memberships. It created or promoted no
clusters and changed no cluster to contested. All eligible Q2 papers have cluster coverage, and
family reciprocity has zero mismatches. `2605.11192` intentionally remains outside a method family
because its non-temporally aligned compact-slot bottleneck does not form a stable family. A matched
continuous-versus-discrete bottleneck study fired and removed the representation-trade-off
reassessment. The other four reassessments remain open and overdue. Phase 2 health passed with
zero errors and 23 empty-family warnings: 22 historical and the one Q2 outlier. The synthesis
summary was appended to the ignored local Phase 2 summary file.

Next: integrate `speech-to-speech` (27 memberships) in two Phase 1 batches, then run Phase 2.

#### `speech-to-speech`

Completed Phase 1 in two oldest-first manifest batches and validated the concept after each batch.
All 27 queued pages used structured claims and contributed 128 claims. Five claims from
`2606.19453` lacked section citations and were retained with `source: not specified`, as required.
Paper relevance was 21 high, 5 medium, and 1 low. Both batches passed Phase 1 health with zero
errors and zero warnings.

1. Batch 1 (20): `2604.16456`, `2604.10065`, `2604.11424`, `2604.16287`, `2604.15804`,
   `2604.20842`, `2604.21406`, `iclr-2026-5o0ZvYzh6B`, `iclr-2026-CcmDDh070o`,
   `iclr-2026-Pv5l6cvfno`, `iclr-2026-h5AiVx0Aiv`, `iclr-2026-l5re5ppqrX`, `2604.27393`,
   `2407.15828`, `2601.16618`, `2605.10199`, `2603.22267`, `2605.16026`, `2605.30792`,
   `2606.00851`.
2. Batch 2 (7): `2606.03241`, `2502.14145`, `2606.06559`, `2606.14528`, `2606.19453`,
   `2606.25529`, `2606.30944`.

Phase 2 mapped 103 high- or medium-relevance claims from all 27 papers into 15 existing clusters
and updated 7 of the 9 method families with 50 Q2 memberships. It created or promoted no clusters
and changed no cluster to contested. Every Q2 paper has cluster coverage, and family reciprocity
has zero mismatches. `2604.20842` intentionally remains outside a method family because it is an
evaluation study rather than a distinct architecture. All six reassessment triggers remain open;
three are overdue. Phase 2 health passed with zero errors and 37 empty-family warnings: 36
historical and the one Q2 outlier. The synthesis summary was appended to the ignored local Phase 2
summary file.

Next: integrate `self-supervised-speech` (26 memberships) in two Phase 1 batches, then run Phase 2.

#### `self-supervised-speech`

Completed Phase 1 in two oldest-first manifest batches and validated the concept after each batch.
All 26 queued pages used structured claims and contributed 122 claims. Ten claims from
`2601.13835` and `2602.00594` lacked section citations and were retained with
`source: not specified`, as required. Paper relevance was 5 high, 15 medium, and 6 low. Both
batches passed Phase 1 health with zero errors and zero warnings.

1. Batch 1 (20): `2604.06356`, `2604.12383`, `iclr-2026-Tf4Lfw85lS`,
   `iclr-2026-uGai5lYHlV`, `2604.25476`, `2407.15828`, `2605.00777`, `2607.01238`,
   `2412.17048`, `2601.03892`, `2601.13835`, `2602.05443`, `2604.06327`, `2602.00594`,
   `2605.06407`, `2605.11192`, `2605.16964`, `2605.23373`, `2604.07467`, `2605.27258`.
2. Batch 2 (6): `2026.swisstext-1.7`, `2604.15923`, `2606.04418`, `2606.09019`,
   `2606.09048`, `2606.28249`.

Phase 2 mapped 68 high- or medium-relevance claims from 24 eligible papers into 14 existing
clusters and updated all 7 method families with 50 Q2 memberships. It created or promoted no
clusters and changed no cluster to contested. Every eligible Q2 paper has cluster coverage, and
family reciprocity has zero mismatches. Four Q2 papers intentionally remain outside method
families because they evaluate representations, accents, speaker embeddings, or consistency
judges rather than instantiate a distinct SSL architecture: `iclr-2026-uGai5lYHlV`,
`2604.25476`, `2605.00777`, and `2604.06327`. New task-conditioned evidence resolved and removed
the speaker-and-prosody-leakage reassessment; the remaining three reassessments are overdue.
Phase 2 health passed with zero errors and 23 empty-family warnings: 19 historical and the four
Q2 outliers. The synthesis summary was appended to the ignored local Phase 2 summary file.

Next: integrate `gan-vocoder` (25 memberships) in two Phase 1 batches, then run Phase 2.

#### `gan-vocoder`

Completed Phase 1 in two oldest-first manifest batches and validated the concept after each batch.
All 25 queued pages used structured claims and contributed 112 claims with no missing sources.
Paper relevance was 2 high, 9 medium, and 14 low after concept-specific review. Both batches
passed Phase 1 health with zero errors and zero warnings.

1. Batch 1 (20): `2603.24116`, `2605.00861`, `iclr-2026-Tf4Lfw85lS`,
   `iclr-2026-U4GXPqm3Va`, `2026.lrec-1.465`, `2026.lrec-1.771`, `2026.lrec-1.859`,
   `2026.sigul-1.11`, `2407.15828`, `2607.01238`, `2601.03892`, `2601.14472`, `2602.05443`,
   `2602.18104`, `2605.12310`, `2605.17085`, `2605.25506`, `2605.06407`, `2605.25930`,
   `2605.25669`.
2. Batch 2 (5): `2606.04418`, `2606.09295`, `2606.09553`, `2606.16668`, `2608.26146`.

Phase 2 mapped 38 high- or medium-relevance claims from 15 eligible papers into 9 existing
clusters and updated all 7 method families with 60 Q2 memberships. It created or promoted no
clusters and changed no cluster to contested. Every eligible Q2 paper has cluster coverage, and
family reciprocity has zero mismatches. `2605.00861` intentionally remains outside a method
family because it compares vocoder behavior rather than instantiating a distinct architecture.
None of the five reassessment triggers fired, and all five remain overdue. Phase 2 health passed
with zero errors and four empty-family warnings: three historical and the one Q2 outlier. The
synthesis summary was appended to the ignored local Phase 2 summary file.

Next: integrate `multilingual-tts` (22 memberships) in two Phase 1 batches, then run Phase 2.

#### `multilingual-tts`

Completed Phase 1 in two oldest-first manifest batches and validated the concept after each batch.
The 22 queued pages contributed 103 claims: 21 pages used structured claims and `2604.01760`
used the legacy format. No claims lacked sources. Paper relevance was 5 high, 7 medium, and 10
low after concept-specific review. Both batches passed Phase 1 health with zero errors and zero
warnings.

1. Batch 1 (20): `2604.01760`, `2604.15804`, `iclr-2026-5o0ZvYzh6B`, `2604.25441`,
   `2604.27393`, `2604.13288`, `2602.04160`, `2602.05207`, `2604.27607`, `2605.05611`,
   `2605.09386`, `2605.10084`, `2605.16964`, `2605.27258`, `2605.30993`, `2605.31530`,
   `2606.03455`, `2606.05852`, `2606.06928`, `2606.09234`.
2. Batch 2 (2): `2606.24320`, `2606.26618`.

Phase 2 mapped 45 high- or medium-relevance claims from 12 eligible papers into 14 existing
clusters and updated 6 of the 7 method families with 50 Q2 memberships. It created or promoted
no clusters and changed no cluster to contested. Every eligible Q2 paper has cluster coverage;
all 22 Q2 papers have method-family coverage, and family reciprocity has zero mismatches. None of
the eight reassessment triggers fired; five remain overdue and three are due in April 2027. Phase
2 health passed with zero errors and 12 historical empty-family warnings; Q2 added none. The
synthesis summary was appended to the ignored local Phase 2 summary file.

Next: integrate `emotion-synthesis` (20 memberships) in one Phase 1 batch, then run Phase 2.

#### `emotion-synthesis`

Completed Phase 1 in one oldest-first manifest batch and validated the concept after the batch.
All 20 queued pages used structured claims and contributed 94 claims with no missing sources.
Paper relevance was 15 high, 4 medium, and 1 low after concept-specific review. Phase 1 health
passed with zero errors and zero warnings.

Batch 1 (20): `2409.18512`, `2603.19798`, `2604.08363`, `2604.08709`, `2604.11424`,
`2604.20842`, `iclr-2026-CcmDDh070o`, `2604.27393`, `2601.22873`, `2601.03170`,
`2601.18094`, `2605.23373`, `2605.27258`, `2606.00851`, `2604.15923`, `2606.14922`,
`2604.19055`, `2606.05367`, `2606.25529`, `2606.28249`.

Phase 2 mapped 82 high- or medium-relevance claims from 19 eligible papers into 15 existing
clusters and updated all 7 method families with 30 Q2 memberships. It created or promoted no
clusters and changed no cluster to contested. Every eligible Q2 paper has cluster coverage, and
family reciprocity has zero mismatches. `2604.20842` and `2606.25529` intentionally remain outside
method families because they evaluate paralinguistic control or expressive translation rather
than instantiating distinct emotion-synthesis architectures. None of the four reassessment triggers
fired, and all four remain overdue. Phase 2 health passed with zero errors and 25 empty-family
warnings: 23 historical and the two Q2 outliers. The synthesis summary was appended to the
ignored local Phase 2 summary file.

Next: integrate `rlhf-speech` (20 memberships) in one Phase 1 batch, then run Phase 2.

#### `rlhf-speech`

Completed Phase 1 in one oldest-first manifest batch and validated the concept after the batch.
All 20 queued pages used structured claims and contributed 97 claims with no missing sources.
Paper relevance was 7 high, 10 medium, and 3 low after concept-specific review. Phase 1 health
passed with zero errors and zero warnings.

Batch 1 (20): `2604.08709`, `2604.10065`, `2604.11424`, `iclr-2026-CcmDDh070o`,
`iclr-2026-F7GmbfyVg9`, `iclr-2026-I9ED9VWZq6`, `iclr-2026-JbLmIoWwDC`,
`iclr-2026-wbttgzp7MT`, `2601.16618`, `2603.22267`, `2605.19541`, `2605.20946`,
`2605.25930`, `2605.27190`, `2605.30993`, `2606.05889`, `2606.09234`, `2606.14528`,
`2606.18323`, `2606.28249`.

Phase 2 mapped 60 high- or medium-relevance claims from 17 eligible papers into 13 existing
clusters and updated all 6 method families with 39 Q2 memberships. It created or promoted no
clusters and changed no cluster to contested. Every eligible Q2 paper has cluster coverage, and
family reciprocity has zero mismatches. `iclr-2026-JbLmIoWwDC` and `2606.09234` intentionally
remain outside method families because their Q2 evidence concerns codec modeling or joint TTS
training rather than a distinct preference- or reward-optimization method. Neither reassessment
trigger fired; one is due in December 2026 and the other in January 2027. Phase 2 health passed
with zero errors and seven empty-family warnings: five historical and the two Q2 outliers. The
synthesis summary was appended to the ignored local Phase 2 summary file.

Next: integrate `prosody-control` (18 memberships) in one Phase 1 batch, then run Phase 2.

#### `prosody-control`

Completed Phase 1 in one oldest-first manifest batch and validated the concept after the batch.
The 18 queued pages contributed 85 claims: 17 pages used structured claims and `2604.01760`
used the legacy format. No claims lacked sources. Paper relevance was 12 high and 6 medium after
concept-specific review. Phase 1 health passed with zero errors and zero warnings.

Batch 1 (18): `2604.01760`, `2603.19798`, `2604.08363`, `2605.27376`, `2604.20842`,
`2604.21164`, `2026.lrec-1.437`, `2601.13835`, `2601.14472`, `2602.17157`,
`2601.03170`, `2601.18094`, `2603.14267`, `2606.05889`, `2606.10029`,
`2604.19055`, `2606.17126`, `2608.26146`.

Phase 2 mapped 70 high- or medium-relevance claims from all 18 papers into 19 existing clusters
and updated all 15 method families with 48 Q2 memberships. It created or promoted no clusters
and changed no cluster to contested. Every Q2 paper has cluster and method-family coverage, and
family reciprocity has zero mismatches. None of the seven reassessment triggers fired, and all
seven remain overdue. Phase 2 health passed with zero errors and 13 historical empty-family
warnings; Q2 added none. The synthesis summary was appended to the ignored local Phase 2 summary
file.

Next: integrate `diffusion-tts` (12 memberships) in one Phase 1 batch, then run Phase 2.

#### `diffusion-tts`

Completed Phase 1 in one oldest-first manifest batch and validated the concept after the batch.
All 12 queued pages used structured claims and contributed 58 claims with no missing sources.
Paper relevance was 6 high and 6 medium after concept-specific review. Phase 1 health passed
with zero errors and zero warnings.

Batch 1 (12): `2603.24116`, `2604.03279`, `iclr-2026-0oXyMbPMtP`,
`iclr-2026-FihSkzyxdv`, `iclr-2026-eLsEjjFODE`, `2602.02591`, `2602.05770`,
`2605.17085`, `2605.25506`, `2605.16964`, `2604.15923`, `2606.17126`.

Phase 2 mapped 54 high- or medium-relevance claims from all 12 papers into 14 existing clusters
and updated 6 of the 7 method families with 16 Q2 memberships. It created no clusters and changed
no cluster to contested. The structured-surrogate diffusion-vocoder cluster was promoted from
emerging to strongly supported after a third independent paper supported noise-range-specific
denoisers for few-step synthesis. Every eligible Q2 paper has cluster coverage, and family
reciprocity has zero mismatches. `2603.24116` intentionally remains outside a method family
because it compares open TTS systems rather than instantiating a diffusion architecture. There
were no reassessment items. Phase 2 health passed with zero errors and eight empty-family
warnings: seven historical and the one Q2 outlier. The synthesis summary was appended to the
ignored local Phase 2 summary file.

Next: integrate `voice-conversion` (12 memberships) in one Phase 1 batch, then run Phase 2.

#### `voice-conversion`

Completed Phase 1 in one oldest-first manifest batch and validated the concept after the batch.
All 12 queued pages used structured claims and contributed 55 claims with no missing sources.
Paper relevance was 9 high and 3 medium after concept-specific review. Phase 1 health passed
with zero errors and zero warnings.

Batch 1 (12): `2604.12456`, `iclr-2026-Tf4Lfw85lS`, `2026.dialres-1.18`,
`2601.03892`, `2601.19781`, `2602.18104`, `2605.12310`, `2602.00594`,
`2605.11192`, `2606.01905`, `2601.18094`, `2606.17126`.

Phase 2 mapped 52 high- or medium-relevance claims from all 12 papers into 17 clusters and
updated all 7 method families with 23 Q2 memberships. It created one emerging cluster for causal
context management in streaming voice conversion, promoted no clusters, and changed no cluster
to contested. Every eligible Q2 paper has cluster coverage, and family reciprocity has zero
mismatches. `2026.dialres-1.18` intentionally remains outside a method family because it uses
retrieval-based conversion as an experimental intervention rather than instantiating a reviewed
conversion architecture. None of the five reassessment triggers fired, and all five remain
overdue. Phase 2 health passed with zero errors and 16 empty-family warnings: 15 historical and
the one Q2 outlier. The synthesis summary was appended to the ignored local Phase 2 summary file.

Next: integrate `disentanglement` (11 memberships) in one Phase 1 batch, then run Phase 2.

#### `disentanglement`

Completed Phase 1 in one oldest-first manifest batch and validated the concept after the batch.
All 11 queued pages used structured claims and contributed 53 claims with no missing sources.
Paper relevance was 8 high and 3 medium after concept-specific review. Phase 1 health passed
with zero errors and zero warnings after normalizing the inserted entries to the target file's
older indented-list layout.

Batch 1 (11): `2604.11424`, `iclr-2026-F7GmbfyVg9`, `2605.00777`, `2601.19781`,
`2602.02591`, `2605.12310`, `2602.00594`, `2605.10084`, `2605.23373`,
`2606.04418`, `2606.17126`.

Phase 2 mapped 49 high- or medium-relevance claims from all 11 papers into 15 existing clusters
and updated 8 of the 10 method families with 20 Q2 memberships. It created or promoted no
clusters and changed no cluster to contested. Every eligible Q2 paper has cluster and
method-family coverage, and family reciprocity has zero mismatches. None of the four reassessment
triggers fired; the explicit-factorization family and Vevo2 role items remain overdue, while the
pitch and objective-metric items are due in January 2027. Phase 2 health passed with zero errors
and 16 historical empty-family warnings; Q2 added none. The synthesis summary was appended to
the ignored local Phase 2 summary file.

Next: integrate `transformer-enc-dec-tts` (11 memberships) in one Phase 1 batch, then run Phase 2.

#### `transformer-enc-dec-tts`

Completed Phase 1 in one oldest-first manifest batch and validated the concept after the batch.
All 11 queued pages used structured claims and contributed 47 claims with no missing sources.
Paper relevance was 3 high, 7 medium, and 1 low after concept-specific review. Phase 1 health
passed with zero errors and zero warnings.

Batch 1 (11): `2603.24116`, `2604.01760`, `2604.12438`, `2605.00861`,
`2026.lrec-1.375`, `2026.lrec-1.437`, `2607.01238`, `2606.01905`,
`2026.swisstext-1.7`, `2606.09553`, `2606.14922`.

Phase 2 mapped 33 high- or medium-relevance claims from 10 eligible papers into 10 existing
clusters and updated 6 of the 7 method families with 22 Q2 memberships. It created or promoted
no clusters and changed no cluster to contested. Every eligible Q2 paper has cluster coverage,
and family reciprocity has zero mismatches. `2603.24116` and `2605.00861` intentionally
remain outside method families because they compare or evaluate TTS systems rather than
instantiating a reviewed encoder-decoder architecture. None of the five reassessment triggers
fired, and all five remain overdue. Phase 2 health passed with zero errors and three empty-family
warnings: one historical and the two Q2 outliers. The synthesis summary was appended to the
ignored local Phase 2 summary file.

Next: integrate `instruction-conditioned-tts` (10 memberships) in one Phase 1 batch, then run Phase 2.

#### `instruction-conditioned-tts`

Completed Phase 1 in one oldest-first manifest batch and validated the concept after the batch.
All 10 queued pages used structured claims and contributed 48 claims with no missing sources.
Paper relevance was 3 high, 6 medium, and 1 low after concept-specific review. Phase 1 health
passed with zero errors and zero warnings.

Batch 1 (10): `2603.19798`, `2604.08363`, `2605.27376`, `2604.17958`,
`2604.20842`, `iclr-2026-F7GmbfyVg9`, `2601.03170`, `2605.31530`,
`2606.06928`, `2606.09098`.

Phase 2 mapped 36 high- or medium-relevance claims from 9 eligible papers into 15 clusters,
including two new emerging clusters for caption-reconstruction objectives and voice-design
diversity. It updated all 9 method families with 27 Q2 memberships. No cluster was promoted or
changed to contested. Every eligible Q2 paper has cluster coverage, and family reciprocity has
zero mismatches. `2605.31530` remains outside the method families because its reviewed claims
concern general LLM text conditioning rather than instruction-conditioned control. None of the
four reassessment triggers fired, and all four remain overdue. Phase 2 health passed with zero
errors and three empty-family warnings: two historical and the Q2 outlier. The synthesis summary
was appended to the ignored local Phase 2 summary file.

Next: integrate `streaming-tts` (10 memberships) in one Phase 1 batch, then run Phase 2.

#### `streaming-tts`

Completed Phase 1 in one oldest-first manifest batch and validated the concept after the batch.
All 10 queued pages used structured claims and contributed 47 claims with no missing sources.
Paper relevance was 6 high and 4 medium after concept-specific review. Phase 1 health passed
with zero errors and zero warnings.

Batch 1 (10): `2604.12438`, `2604.15804`, `2604.12456`,
`iclr-2026-0oXyMbPMtP`, `iclr-2026-Tf4Lfw85lS`, `2601.20094`, `2602.17157`,
`2605.10199`, `2606.06559`, `2606.30944`.

Phase 2 mapped 36 high- or medium-relevance claims from all 10 papers into 14 existing clusters
and updated 3 of the 5 method families with 14 Q2 memberships. It created or promoted no
clusters and changed no cluster to contested. Every eligible Q2 paper has cluster coverage, and
family reciprocity has zero mismatches. `iclr-2026-0oXyMbPMtP` remains outside the method
families because its diffusion and state-space conditioning design does not fit an existing
family and does not justify a one-paper family. None of the five reassessment triggers fired,
and all five remain overdue. Phase 2 health passed with zero errors and four empty-family
warnings: three historical and the Q2 outlier. The synthesis summary was appended to the ignored
local Phase 2 summary file.

Next: integrate `speaker-adaptation` (5 memberships) in one Phase 1 batch, then run Phase 2.

#### `speaker-adaptation`

Completed Phase 1 in one oldest-first manifest batch and validated the concept after the batch.
All 5 queued pages used structured claims and contributed 22 claims with no missing sources.
Paper relevance was 1 high, 3 medium, and 1 low after concept-specific review. Phase 1 health
passed with zero errors and zero warnings.

Batch 1 (5): `2603.24116`, `2602.04160`, `2602.18104`, `2605.25962`,
`2608.26146`.

Phase 2 mapped 12 high- or medium-relevance claims from 4 eligible papers into 6 existing
clusters and updated 2 of the 7 method families with 4 Q2 memberships. It created or promoted
no clusters and changed no cluster to contested. Every eligible Q2 paper has cluster coverage,
and family reciprocity has zero mismatches. `2603.24116` remains outside the method families
because it is a cross-architecture benchmark; `2602.18104` remains outside because its reviewed
claims concern one-step voice conversion rather than speaker adaptation. None of the five
reassessment triggers fired, and all five remain overdue. Phase 2 health passed with zero errors
and thirteen empty-family warnings: eleven historical and the two Q2 outliers. The synthesis
summary was appended to the ignored local Phase 2 summary file.

Next: integrate `singing` (4 memberships) in one Phase 1 batch, then run Phase 2.

#### `singing`

Completed Phase 1 in one oldest-first manifest batch and validated the concept after the batch.
All 4 queued pages used structured claims and contributed 20 claims with no missing sources.
Paper relevance was 2 high and 2 medium after concept-specific review. Phase 1 health passed
with zero errors and zero warnings.

Batch 1 (4): `2605.12310`, `2601.18094`, `2606.05852`, `2606.17126`.

Phase 2 mapped 19 high- or medium-relevance claims from all 4 papers into 9 clusters, including
one new emerging cluster for scenario-specific experts in unified speech and singing conversion.
It updated all 5 method families with 9 Q2 memberships. No cluster was promoted or changed to
contested. Every eligible Q2 paper has cluster and method-family coverage, and family reciprocity
has zero mismatches. None of the five reassessment triggers fired, and all five remain overdue.
Phase 2 health passed with zero errors and three historical empty-family warnings; Q2 added none.
The synthesis summary was appended to the ignored local Phase 2 summary file.

Next: integrate `fine-tuning` (2 memberships) in one Phase 1 batch, then run Phase 2.

#### `fine-tuning`

Completed Phase 1 in one oldest-first manifest batch and validated the concept after the batch.
Both queued pages used structured claims and contributed 9 claims with no missing sources. Paper
relevance was 1 high and 1 medium after concept-specific review. Phase 1 health passed with zero
errors and zero warnings.

Batch 1 (2): `2606.05367`, `2606.26618`.

Phase 2 mapped 5 high- or medium-relevance claims from both papers into 4 clusters, including two
new emerging clusters for architecture-dependent task-vector transfer and perceptual adapter
selection. It created the first method family for the concept, with reciprocal membership for the
existing adapter study and the new low-rank adaptation study. No cluster was promoted or changed
to contested. Every eligible Q2 paper has cluster coverage, and family reciprocity has zero
mismatches. `2606.05367` remains outside the family because its weight-space task-vector analysis
does not instantiate parameter-efficient adaptation. Neither reassessment trigger fired, and both
remain overdue. Phase 2 health passed with zero errors and one Q2 empty-family warning. The
synthesis summary was appended to the ignored local Phase 2 summary file.

Q2 concept integration is complete: all 573 manifest memberships were processed in 39 Phase 1
batches, and all 23 concepts completed Phase 2. Next: run cross-concept reconciliation against the
completed Q2 claim graphs.

## Reconciliation

Candidate generation on 2026-12-01 produced 5,629 deterministic shared-evidence candidates across
eight themes. Two independent generations were byte-identical before the required `human_review`
field was added to the run record. The in-progress run is
`_claims/_reconciliation/runs/2026-Q2.yaml`; the existing registry was not rewritten. Reconciliation
health reports the expected 5,629-pending warning plus 22 derived-evidence errors across all 11
broader claims, whose member evidence changed during Q2 integration. Those errors will be cleared
only through reviewed Q2 carry-forward and refresh decisions.

Evaluation theme-wide agent triage is complete and recorded in
`docs/records/2026-12-01-q2-evaluation-agent-triage.yaml`. All 1,102 candidates were reviewed: 215
are proposed acceptances, 887 proposed rejections, and none deferred. The proposed acceptances
comprise 195 current-authority resolutions, seven metric-validity and multidimensional-coverage
relationships, eight architecture/latency/quality relationships, four preference-alignment
boundary relationships, and one fairness/bias evaluation relationship. Proposed rejections comprise
764 unchanged Q1 scope gaps, 65 Q1 scope gaps with added shared evidence but no proposition-level
closure, and 58 newly emitted scope mismatches. Agent triage is advisory: no Q2 disposition or
registry change has been written. Human review begins with the 195-candidate existing-authority
carry-forward bundle.

### Reconciliation closure

Human review finalized all eight themes. The run closed with **1,266 accepted**, **4,363
rejected**, **0 deferred**, and **0 pending** decisions across all **5,629 candidates**. The
human-approved registry contains 921 direct relationships and 11 broader claims. Reconciliation
health passes with zero errors; the two retained warnings are the accepted historical baseline:
15 `agent_proposed` registry records remain non-authoritative, and one prior high-similarity
rejection remains intentionally separate.

### Snapshot, render, and report

The immutable retrospective snapshot was published at
`_claims/_reconciliation/snapshots/2026-Q2.yaml`. It contains 942 included papers, 783 baseline
papers, 159 Q2 activity papers, 573 activity concept memberships, 470 local claim clusters, and
11 reviewed broader claims. Its digest is
`sha256:2997480452954408e67c83329787243c48b9a4caed0dc4d8c9b00dc2cb2c4b11`.

On 2026-12-16, all 23 concept Overview/In Depth pairs were refreshed against the completed Q2
claim graphs. Nineteen pairs used light mode because their organization remained stable.
`fine-tuning`, `instruction-conditioned-tts`, `singing`, and `voice-conversion` used full mode
because Q2 introduced new claim clusters. The field overview and concept index were refreshed,
and the render health module passed with zero errors and zero warnings.

The snapshot-backed quarterly report was generated at `reports/quarterly/2026-Q2.md` and added to
the reports index. All 18 cited paper IDs occur in the published snapshot. The report and living
pages keep their authorities separate: the report reads the immutable Q2 snapshot, while current
concept pages read the live claim YAMLs and human-approved registry.

### Release boundary

The integration and reconciliation source commits are infrastructure `275c3ba` and content
`4f262bd`; the published snapshot commit is content `a860f8a`; the final render/report commit is
content `ad5c6f8`, and completion documentation was first committed as infrastructure `9bf1f33`.
The released content main commit is `1ba64547244a388de6de04af95f589db4e5e38b8`; infrastructure
commit `3f533b24fb4693a79524315f18ffd912618a6efe` points the site at that exact revision. Deployment
completion was confirmed by the user on 2026-12-16. The MaskGCT membership review and duplicate
speech-LM survey evidence merge were discovered outside the Q2 closure boundary and are explicitly
deferred to the next corrective or Q3 integration pass; neither reopens this snapshot or report.
The private ingestion handoff note
`Q2_INTEGRATION_INGESTION_HANDOFF.local.md` remains untracked and must not be committed.
