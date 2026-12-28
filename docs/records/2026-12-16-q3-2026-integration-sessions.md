# Q3 2026 Integration Session

- **Opened:** 2026-12-16
- **Status:** Archived. Q3 content is on main. Release verification follows the session log.
- **Evidence window:** July 1 through September 30, 2026, inclusive, by canonical `published_date`.
- **Snapshot baseline cutoff:** June 30, 2026.

This record is the operating authority for Q3 concept integration, reconciliation, rendering,
snapshotting, reporting, and release. Follow the [integration protocol](../integration-protocol.md)
and the integration-agent skill. The published Q2 snapshot and report remain immutable.

## Worktrees and starting boundary

| Repository | Worktree | Branch | Starting commit |
|---|---|---|---|
| Infrastructure | `speech-generation-wiki-infra-q3-integrate` | `work/q3-2026-integration` | `0134309e79616a7f3f7aff98dcfb0b388e95150f` |
| Content | `speech-generation-wiki-content-q3-integrate` | `work/q3-2026-integration` | `931571d1391f702145c5c6046d332c106dab995e` |

All validation and manifest commands must use the explicit Q3 content path. Do not write through
the infrastructure repository's `wiki/` submodule. Parallel ingestion may continue only with
checkpoint merges that preserve the frozen Q3 manifest and shared-file history.

Both integration branches are local-only and must not be pushed to `origin`. When local `main`
advances, merge the relevant local `main` branch into its integration worktree and revalidate the
boundary; do not use a remote feature branch as the synchronization mechanism. At release, merge
the completed integration branches into local content and infrastructure `main` in dependency
order, validate there, and push only `main`.

## Quarter-close authority

- Archived ingest record: `docs/records/2026-12-16-q3-2026-ingestion-sessions.md`.
- Venue check: `docs/records/2026-12-16-q3-venue-check.yaml`; it moved 14 pages to Q4,
  re-dated two within Q3, and retained 19 accepted-but-unverified venue claims in Q3 by explicit
  user decision because no authoritative proceedings record was available.
- Q3 citation-discovery refresh: `docs/records/2026-12-16-discovery-quarterly-top100-2026Q3.md`.
  Its seven papers date from 2020–2024 and therefore do not enter the Q3 quarter manifest; they
  belong to the separate historical corrective-integration queue.
- Q3 ingestion is closed at 381 ingested pages in the canonical date window and zero accepted
  records awaiting ingest.

## Starting health baseline

The full suite was run against the explicit Q3 content checkout on 2026-12-16.

| Module | Result | Errors | Accepted warnings / notes |
|---|---|---:|---|
| agents | PASS | 0 | 0 warnings; 8 workflows |
| ingest | PASS | 0 | 1,158 warnings; 1,457 paper pages |
| integrate | PASS | 0 | 410 warnings; 3,918 entries and 470 clusters |
| metadata | PASS | 0 | 71 warnings; 1,490 active records |
| reconcile | PASS | 0 | 2 historical warnings; 921 relationships and 11 broader claims |
| render | PASS | 0 | 0 warnings; 23 concept pairs |

## Deterministic manifest preview

Two independent temporary previews were byte-identical.

- File SHA-256: `15d23bd629cc9d8705d3498cd6bd5538246a2c821296701b92272876b3f261b9`
- Embedded canonical digest: `e8385a80ca3f75dc36a3125a440a67a9b23fb4f184355509de8c54f1855109dc`
- Validation errors: 0

| Measure | Preview value |
|---|---:|
| Eligible non-Tier-2 pages | 381 |
| Pages with canonical concept assignments | 377 |
| Intentionally unassigned pages | 4 |
| Affected concepts | 23 |
| Candidate memberships | 1,160 |
| Memberships already present | 0 |
| Phase 1 queue | 1,160 |

The intentionally unassigned pages are `2608.12814`, `2609.24267`, `2603.17061`, and
`2606.22009`. Canonical-date preflight confirmed their empty assignments: the first two are G2P
or text-normalization front-end engineering outside the canonical concept registry, the third is
a non-generative prosody-data collection protocol, and the fourth is a G2P benchmark with only a
small downstream TTS probe. None supplies concept-local evidence for an existing canonical graph.

## Canonical-date preflight

Completed 2026-12-16 against the explicit Q3 content worktree with zero errors:

- all 16 applied venue-check entries agree across metadata, page frontmatter, and the catalog
  (14 move to Q4 and two remain in Q3 with corrected proceedings dates);
- all 19 accepted-but-unverified venue claims remain ingested in the Q3 date window under the
  quarter-close decision and each has exactly one catalog row;
- the four intentionally unassigned pages agree across metadata, page frontmatter, and catalog;
- both worktrees are clean and contain the recorded starting commits; and
- the full health suite passes with zero errors in every module.

Two fresh temporary manifest generations were byte-identical and reproduce the bootstrap values:
file SHA-256 `15d23bd629cc9d8705d3498cd6bd5538246a2c821296701b92272876b3f261b9`,
embedded digest `e8385a80ca3f75dc36a3125a440a67a9b23fb4f184355509de8c54f1855109dc`,
381 eligible pages, 377 assigned pages, four intentionally unassigned pages, 23 concepts, and
1,160 Phase 1 memberships.

### Approved concept order

The user approved this largest-queue-first order on 2026-12-16. Within each concept, Phase 1
remains oldest-first in batches of at most 20.

| # | Concept | Q3 memberships |
|---:|---|---:|
| 1 | `subjective-evaluation` | 214 |
| 2 | `flow-matching` | 89 |
| 3 | `zero-shot-tts` | 87 |
| 4 | `spoken-language-model` | 69 |
| 5 | `evaluation-metrics` | 65 |
| 6 | `autoregressive-codec-tts` | 64 |
| 7 | `self-supervised-speech` | 58 |
| 8 | `neural-codec` | 57 |
| 9 | `speech-to-speech` | 51 |
| 10 | `multilingual-tts` | 48 |
| 11 | `emotion-synthesis` | 47 |
| 12 | `rlhf-speech` | 39 |
| 13 | `prosody-control` | 38 |
| 14 | `instruction-conditioned-tts` | 36 |
| 15 | `voice-conversion` | 31 |
| 16 | `diffusion-tts` | 30 |
| 17 | `gan-vocoder` | 30 |
| 18 | `disentanglement` | 25 |
| 19 | `streaming-tts` | 24 |
| 20 | `fine-tuning` | 18 |
| 21 | `speaker-adaptation` | 14 |
| 22 | `transformer-enc-dec-tts` | 14 |
| 23 | `singing` | 12 |

### Preview reproduction command

```bash
/Users/sribeiro/Documents/Coding/speech-generation-wiki/speech-generation-wiki-infra/.venv/bin/python \
  scripts/freeze_integration_manifest.py \
  --wiki-dir /Users/sribeiro/Documents/Coding/speech-generation-wiki/speech-generation-wiki-content-q3-integrate \
  --quarter 2026-Q3 \
  --start 2026-07-01 \
  --end 2026-09-30 \
  --infra-commit 0134309e79616a7f3f7aff98dcfb0b388e95150f \
  --content-commit 931571d1391f702145c5c6046d332c106dab995e \
  --output docs/records/2026-12-16-q3-2026-integration-manifest.json
```

The tracked manifest was generated twice after approval and the copies were byte-identical. Its
file SHA-256 is `15d23bd629cc9d8705d3498cd6bd5538246a2c821296701b92272876b3f261b9`;
its embedded canonical digest is
`e8385a80ca3f75dc36a3125a440a67a9b23fb4f184355509de8c54f1855109dc`.
`tests/test_integration_manifest.py` passes.

## Separate corrective-integration queue

The following work is deliberately outside the Q3 quarter manifest and must not be mixed into its
membership counts:

1. Review MaskGCT's historical concept membership.
2. Merge duplicate speech-LM survey evidence from `2410.03751` into canonical
   `2025.acl-long.682`.
3. Integrate the pre-Q3 citation-discovery additions, including the seven papers from the 2026Q3
   refresh, through a bounded historical corrective pass.
4. Handle the two Q4 2025 ASRU late additions through their existing bounded correction item.

These corrections may be executed in the Q3 worktrees, but each needs an explicit manifest and
must preserve all published snapshots and reports.

**Sequencing decision (user, 2026-12-16):** run this corrective queue after Q3 publication. It
must not delay or alter the frozen Q3 quarter manifest.

## Gates before Phase 1

1. [x] Reconfirm both worktrees are clean and still contain the recorded starting commits.
2. [x] Complete canonical-date preflight against the quarter-close venue record, including the 19
   accepted-but-unverified Q3 pages and the four intentionally unassigned pages.
3. [x] Decide whether the separate corrective queue runs before Q3 Phase 1 or after Q3 publication;
   do not fold it into the quarter manifest.
4. [x] Generate the tracked Q3 manifest twice, verify byte identity, record its file and embedded
   digests, and approve the concept order.
5. [x] Only then begin Phase 1 with the first oldest-first `subjective-evaluation` batch.

## Session log

Bootstrap completed: dedicated worktrees created, full health baseline passed, and two temporary
manifest previews matched exactly. No claim YAML, reconciliation state, rendered page, snapshot,
or report was changed. The Q3 manifest is not yet frozen and Phase 1 has not started.

Canonical-date preflight completed with zero errors. The venue-check cohort, the 19 deferred
accepted-but-unverified papers, the four intentionally unassigned pages, metadata/page dates, and
catalog rows all reconcile. Two new temporary manifest generations remained byte-identical to the
bootstrap preview. Awaiting the corrective-queue sequencing decision and approval of the proposed
largest-queue-first concept order before writing the tracked manifest.

The user approved both remaining decisions: defer the separate historical corrective queue until
after Q3 publication and use the proposed largest-queue-first concept order. The tracked manifest
was generated twice, matched byte-for-byte, reproduced the preview digests and counts, and passed
its unit test. Phase 1 may now begin with the first 20 `subjective-evaluation` IDs in manifest
order.

`subjective-evaluation` Phase 1 batch 1 completed in exact manifest order: 20 paper entries and 96
structured claims were added, moving the concept from 384 to 404 total papers and the Q3 queue
from 0/214 to 20/214. All claims from every paper page were preserved. One citation containing
nested parentheses was repaired during validation; no claim now has `source: not specified`.
Concept-scoped Phase 1 health passes with zero errors and zero warnings. There are 194 Q3
memberships left; the next oldest paper is `2607.02633`.

`subjective-evaluation` Phase 1 batch 2 completed in exact manifest order: 20 entries and 97
structured claims moved the Q3 queue from 20/214 to 40/214. Exact-set, duplicate-ID, source,
method-family, date, and schema checks pass. Concept-scoped Phase 1 health passes with zero errors
and zero warnings. There are 174 memberships left; the next oldest paper is `2608.03011`.

`subjective-evaluation` Phase 1 batch 3 completed in exact manifest order: 20 entries and 97
structured claims moved the Q3 queue from 40/214 to 60/214. One environment-aware TTS entry was
corrected from low to medium concept relevance because its WER-confounding claim directly bears on
the boundary between automatic and listener evaluation. Exact-set and concept-scoped Phase 1
health checks pass with zero errors and zero warnings. There are 154 memberships left; the next
oldest paper is `2608.31035`.

`subjective-evaluation` Phase 1 batch 4 completed in exact manifest order: 20 entries and 97
structured claims moved the Q3 queue from 60/214 to 80/214. One spoken-dialogue entry was corrected
from low to medium concept relevance because its three-rater paralinguistic-appropriateness result
is direct subjective evidence. Exact-set and concept-scoped Phase 1 health checks pass with zero
errors and zero warnings. There are 134 memberships left; the next oldest paper is `2609.20124`.

`subjective-evaluation` Phase 1 batch 5 completed in exact manifest order: 20 entries and 89
structured claims moved the Q3 queue from 80/214 to 100/214. Exact-set, duplicate-ID, source,
method-family, date, and schema checks pass. Concept-scoped Phase 1 health passes with zero errors
and zero warnings. There are 114 memberships left; the next oldest paper is `2603.14328`.

`subjective-evaluation` Phase 1 batch 6 completed in exact manifest order: 20 entries and 94
structured claims moved the Q3 queue from 100/214 to 120/214. Exact-set, duplicate-ID, source,
method-family, date, and schema checks pass. Concept-scoped Phase 1 health passes with zero errors
and zero warnings. There are 94 memberships left; the next oldest paper is `2606.11611`.

`subjective-evaluation` Phase 1 batch 7 completed in exact manifest order: 20 entries and 87
structured claims moved the Q3 queue from 120/214 to 140/214. Exact-set, duplicate-ID, source,
method-family, date, and schema checks pass. Concept-scoped Phase 1 health passes with zero errors
and zero warnings. There are 74 memberships left; the next oldest paper is `2606.25403`.

`subjective-evaluation` Phase 1 batch 8 completed in exact manifest order: 20 entries and 84
structured claims moved the Q3 queue from 140/214 to 160/214. Exact-set, duplicate-ID, source,
method-family, date, and schema checks pass. Concept-scoped Phase 1 health passes with zero errors
and zero warnings. There are 54 memberships left; the next oldest paper is
`interspeech-2026-0616`.

`subjective-evaluation` Phase 1 batch 9 completed in exact manifest order: 20 entries and 88
structured claims moved the Q3 queue from 160/214 to 180/214. Exact-set, duplicate-ID, source,
method-family, date, and schema checks pass. Concept-scoped Phase 1 health passes with zero errors
and zero warnings. There are 34 memberships left; the next oldest paper is
`interspeech-2026-1531`.

`subjective-evaluation` Phase 1 batch 10 completed in exact manifest order: 20 entries and 92
structured claims moved the Q3 queue from 180/214 to 200/214. Five Evidence citations on
`interspeech-2026-2018` ended with a period after the italic source marker, so their sources were
recovered from the paper page and normalized in the YAML. Exact-set, duplicate-ID, source,
method-family, date, and schema checks pass. Concept-scoped Phase 1 health passes with zero errors
and zero warnings. There are 14 memberships left; the next oldest paper is
`interspeech-2026-2764`.

`subjective-evaluation` Phase 1 batch 11 completed in exact manifest order: the final 14 entries
and 63 structured claims moved the Q3 queue from 200/214 to exact closure at 214/214 through
`2610.00735`. Exact full-queue, duplicate-ID, source, method-family, date, and schema checks pass.
Concept-scoped Phase 1 health passes with zero errors and zero warnings. Phase 2 remains pending;
the next concept in the approved Phase 1 order is `flow-matching`, beginning at `2607.00946`.

`subjective-evaluation` Phase 2 completed across the full 598-paper concept graph. All 665 Q3
high- or medium-relevance claims were synthesized into the 18 existing claim clusters; the Q3
evidence reinforced those propositions without requiring a new cluster or a status transition.
Seven existing method families received 305 Q3 memberships across 180 architecture-specified
entries. The other 34 Q3 entries have no declared generation architecture and remain intentionally
unassigned, bringing the concept-wide architecture-unspecified total to 120. Three open questions
and three trend notes were added, all 18 cluster caveats and review dates were refreshed, and the
required 127-word local cluster summary was recorded. No reassessment item was pending. Phase 2
health passes with zero errors and 120 expected method-family coverage warnings. The concept is now
complete through Phase 2; the next Phase 1 concept is `flow-matching` at `2607.00946`.
The corpus-wide suite passes every integration-owned module, but the reconciliation module now
reports nine `broader_evidence_derived` errors across four reviewed broader claims because their
derived paper lists predate the Q3 cluster additions. The integration agent does not edit the
reviewed reconciliation registry; those derivations are queued for the later Q3 reconciliation
phase.

`flow-matching` Phase 1 batch 1 completed in exact manifest order: 20 paper entries and 97
structured claims moved the Q3 queue from 0/89 to 20/89. Exact-set, duplicate-ID, source,
method-family, date, and schema checks pass. Concept-scoped Phase 1 health passes with zero errors
and zero warnings. There are 69 memberships left; the next oldest paper is `2607.29363`.

`flow-matching` Phase 1 batch 2 completed in exact manifest order: 20 paper entries and 97
structured claims moved the Q3 queue from 20/89 to 40/89. Exact-set, duplicate-ID, source,
method-family, date, and schema checks pass. Concept-scoped Phase 1 health passes with zero errors
and zero warnings. There are 49 memberships left; the next oldest paper is `2606.13989`.

`flow-matching` Phase 1 batch 3 completed in exact manifest order: 20 paper entries and 89
structured claims moved the Q3 queue from 40/89 to 60/89. Exact-set, duplicate-ID, source,
method-family, date, and schema checks pass. Concept-scoped Phase 1 health passes with zero errors
and zero warnings. There are 29 memberships left; the next oldest paper is `2606.23176`.

`flow-matching` Phase 1 batch 4 completed in exact manifest order: 20 paper entries and 90
structured claims moved the Q3 queue from 60/89 to 80/89. Exact-set, duplicate-ID, source,
method-family, date, and schema checks pass. Concept-scoped Phase 1 health passes with zero errors
and zero warnings. There are 9 memberships left; the next oldest paper is
`interspeech-2026-3366`.

`flow-matching` Phase 1 batch 5 completed in exact manifest order: the final 9 paper entries and
43 structured claims moved the Q3 queue from 80/89 to exact closure at 89/89 through
`2610.00735`. The five Phase 1 batches preserved 416 claims in total. Exact full-queue,
duplicate-ID, source, method-family, date, and schema checks pass. Concept-scoped Phase 1 health
passes with zero errors and zero warnings. Phase 2 is next.

`spoken-language-model` Phase 2 completed across the full 315-paper concept graph. All 174 Q3
high- or medium-relevance claims were synthesized into 15 of the 19 existing claim clusters; no
new cluster or status transition was required. Nine method families received 97 Q3 memberships
across 55 architecture-specified entries. The other 14 Q3 entries remain intentionally unassigned
because they are architecture-unspecified evaluation, security, or dialogue-control evidence.
Three open questions and three trend notes were added. The full-duplex family-boundary
reassessment remains open because Q3 adds breadth but no matched unified-versus-modular
comparison. The required local cluster summary was recorded. Phase 2 health passes with zero
errors and 69 expected method-family coverage warnings, 14 from Q3. The next Phase 1 concept is
`evaluation-metrics`, beginning at `2026.acl-long.6`.

`flow-matching` Phase 2 completed across the full 285-paper concept graph. All 151 Q3 high- or
medium-relevance claims were synthesized across 44 claim clusters: 24 existing clusters were
updated and five emerging clusters were added for sampling confidence, proxy reranking,
security/provenance, multidimensional evaluation trade-offs, and differentiable conditioning or
interpretable refinement. Seven method families received 135 Q3 memberships across 87 entries;
two Q3 entries remain intentionally unassigned because one lacks a declared architecture and one
is diffusion-only context. Six new continuous-autoregressive systems fired the family
reassessment trigger, establishing that pattern as a durable third architectural branch; the
queue item was closed. Three open questions and three trend notes were added, and the required
129-word local cluster summary was recorded. Phase 2 health passes with zero errors and 11
expected method-family coverage warnings, only two from Q3. The next Phase 1 concept is
`zero-shot-tts`, beginning at `2026.iwslt-1.12`.

`zero-shot-tts` Phase 1 batch 1 completed in exact manifest order: 20 paper entries and 96
structured claims moved the Q3 queue from 0/87 to 20/87. Validation caught and corrected the
older claim YAML's unindented paper-list boundary before the batch was recorded. Exact-set,
duplicate-ID, source, method-family, date, and schema checks pass. Concept-scoped Phase 1 health
passes with zero errors and zero warnings. There are 67 memberships left; the next oldest paper
is `2608.11593`.

`zero-shot-tts` Phase 1 batch 2 completed in exact manifest order: 20 paper entries and 96
structured claims moved the Q3 queue from 20/87 to 40/87. Exact-set, duplicate-ID, source,
method-family, date, and schema checks pass. Concept-scoped Phase 1 health passes with zero errors
and zero warnings. There are 47 memberships left; the next oldest paper is `2602.19574`.

`zero-shot-tts` Phase 1 batch 3 completed in exact manifest order: 20 paper entries and 89
structured claims moved the Q3 queue from 40/87 to 60/87. Exact-set, duplicate-ID, source,
method-family, date, and schema checks pass. Concept-scoped Phase 1 health passes with zero errors
and zero warnings. There are 27 memberships left; the next oldest paper is `2606.26534`.

`zero-shot-tts` Phase 1 batch 4 completed in exact manifest order: 20 paper entries and 90
structured claims moved the Q3 queue from 60/87 to 80/87. Exact-set, duplicate-ID, source,
method-family, date, and schema checks pass. Concept-scoped Phase 1 health passes with zero errors
and zero warnings. There are 7 memberships left; the next oldest paper is `2609.36324`.

`zero-shot-tts` Phase 1 batch 5 completed in exact manifest order: the final 7 paper entries and
34 structured claims moved the Q3 queue from 80/87 to exact closure at 87/87 through
`2610.00662`. The five Phase 1 batches preserved 405 claims in total. Exact full-queue,
duplicate-ID, source, method-family, date, and schema checks pass. Concept-scoped Phase 1 health
passes with zero errors and zero warnings. Phase 2 is next.

`zero-shot-tts` Phase 2 completed across the full 441-paper concept graph. All 245 Q3 high- or
medium-relevance claims were synthesized into the 21 existing claim clusters; no new cluster or
status transition was required. Nine method families received 153 Q3 memberships across 78
architecture-specified entries. The other nine Q3 entries remain intentionally unassigned because
their pages omit a generation architecture or contribute evaluation and conditioning evidence
without defining a family-level generator. Three open questions and three trend notes were added,
and the required 123-word local cluster summary was recorded. Phase 2 health passes with zero
errors and 33 expected method-family coverage warnings, nine from Q3. The next Phase 1 concept is
`spoken-language-model`, beginning at `2026.acl-long.6`.

Recovery audit on 2026-12-19 confirmed exact frozen-manifest closure for all three completed
concepts, removed the temporary zero-shot extraction helpers, restored chronological session-log
ordering, and passed the manifest test, diff checks, and all integration-owned health modules. The
corpus-wide suite now reports 15 expected `broader_evidence_derived` errors across seven reviewed
broader claims because their derived paper lists predate the completed Q3 syntheses. Reconciliation
owns those lists; they remain queued for the later Q3 reconciliation phase.

`spoken-language-model` Phase 1 batch 1 completed in exact manifest order: 20 paper entries and
98 structured claims moved the Q3 queue from 0/69 to 20/69. Exact-set, duplicate-ID, source,
method-family, date, and schema checks pass. Concept-scoped Phase 1 health passes with zero errors
and zero warnings. There are 49 memberships left; the next oldest paper is `2607.16870`.

`spoken-language-model` Phase 1 batch 2 completed in exact manifest order: 20 paper entries and
97 structured claims moved the Q3 queue from 20/69 to 40/69. Exact-set, duplicate-ID, source,
method-family, date, and schema checks pass. Concept-scoped Phase 1 health passes with zero errors
and zero warnings. There are 29 memberships left; the next oldest paper is `2609.13814`.

`spoken-language-model` Phase 1 batch 3 completed in exact manifest order: 20 paper entries and
96 structured claims moved the Q3 queue from 40/69 to 60/69. Exact-set, duplicate-ID, source,
method-family, date, and schema checks pass. Concept-scoped Phase 1 health passes with zero errors
and zero warnings. There are 9 memberships left; the next oldest paper is `2606.23052`.

`spoken-language-model` Phase 1 batch 4 completed in exact manifest order: the final 9 paper
entries and 40 structured claims moved the Q3 queue from 60/69 to exact closure at 69/69 through
`2609.40198`. The four Phase 1 batches preserved 331 claims in total. Exact full-queue,
duplicate-ID, source, method-family, date, and schema checks pass. Concept-scoped Phase 1 health
passes with zero errors and zero warnings. Phase 2 is next.

`spoken-language-model` Phase 2 completed across the full 315-paper concept graph. All 174 Q3
high- or medium-relevance claims were synthesized into 15 of the 19 existing claim clusters; no
new cluster or status transition was required. Nine method families received 97 Q3 memberships
across 55 architecture-specified entries. The other 14 Q3 entries remain intentionally unassigned
because their pages omit a generation architecture or contribute evaluation, safety, and dialogue
evidence without defining a family-level generator. Three open questions and three trend notes
were added. The existing `full_duplex_streaming_dialogue_family_boundaries` reassessment remains
open because Q3 supplies no matched unified-versus-modular comparison. Phase 2 health passes with
zero errors and 69 expected method-family coverage warnings, 14 from Q3. The next Phase 1 concept
is `evaluation-metrics`, beginning at `2026.acl-long.6`. The corpus-wide suite passes every
integration-owned module and reports 17 expected `broader_evidence_derived` errors across eight
broader claims; reconciliation owns those stale derived lists for its later Q3 phase.

`neural-codec` Phase 1 batch 1 completed in exact manifest order: 20 paper entries and 95
structured claims moved the Q3 queue from 0/57 to 20/57; 78 claims are high or medium relevance.
Exact-set, duplicate-ID, source, method-family, date, and schema checks pass. Concept-scoped Phase
1 health passes with zero errors and zero warnings. There are 37 memberships left; the next oldest
paper is `2609.17509`.

`neural-codec` Phase 1 batch 2 completed in exact manifest order: 20 paper entries and 92
structured claims moved the Q3 queue from 20/57 to 40/57; 66 claims are high or medium relevance.
Exact-set, duplicate-ID, source, method-family, date, and schema checks pass. Concept-scoped Phase
1 health passes with zero errors and zero warnings. There are 17 memberships left; the next oldest
paper is `2606.16969`.

`neural-codec` Phase 1 batch 3 completed in exact manifest order: the final 17 paper entries and
79 structured claims moved the Q3 queue from 40/57 to exact closure at 57/57 through
`2609.36951`. The three Phase 1 batches preserved 266 claims in total, 215 at high or medium
relevance. Exact full-queue, duplicate-ID, source, method-family, date, and schema checks pass.
Concept-scoped Phase 1 health passes with zero errors and zero warnings. Phase 2 is next.

`evaluation-metrics` Phase 1 batch 1 completed in exact manifest order: 20 paper entries and 97
structured claims moved the Q3 queue from 0/65 to 20/65. Exact-set, duplicate-ID, source,
method-family, date, and schema checks pass. Concept-scoped Phase 1 health passes with zero errors
and zero warnings. There are 45 memberships left; the next oldest paper is `2609.14817`.

`evaluation-metrics` Phase 1 batch 2 completed in exact manifest order: 20 paper entries and 94
structured claims moved the Q3 queue from 20/65 to 40/65. Exact-set, duplicate-ID, source,
method-family, date, and schema checks pass. Concept-scoped Phase 1 health passes with zero errors
and zero warnings. There are 25 memberships left; the next oldest paper is `2604.22821`.

`evaluation-metrics` Phase 1 batch 3 completed in exact manifest order: 20 paper entries and 90
structured claims moved the Q3 queue from 40/65 to 60/65. Exact-set, duplicate-ID, source,
method-family, date, and schema checks pass. Concept-scoped Phase 1 health passes with zero errors
and zero warnings. There are 5 memberships left; the next oldest paper is
`interspeech-2026-2730`.

`evaluation-metrics` Phase 1 batch 4 completed in exact manifest order: the final 5 paper entries
and 23 structured claims moved the Q3 queue from 60/65 to exact closure at 65/65 through
`2610.08834`. The four Phase 1 batches preserved 304 claims in total. Exact full-queue,
duplicate-ID, source, method-family, date, and schema checks pass. Concept-scoped Phase 1 health
passes with zero errors and zero warnings. Phase 2 is next.

`evaluation-metrics` Phase 2 completed across the full 514-paper concept graph. All 260 Q3 high-
or medium-relevance claims were synthesized into 28 existing and 3 new claim clusters. The new
reward-hacking, pairwise-control, and context-dependent-ranking clusters are strongly supported.
Seventeen method families received 154 Q3 memberships across all 65 entries, leaving no Q3 entry
unassigned. Three open questions and three trend notes were added. All five existing reassessments
remain open because Q3 did not meet their specific replication triggers. Phase 2 health passes
with zero errors and 22 expected historical method-family coverage warnings, none from Q3. The next
Phase 1 concept is `autoregressive-codec-tts`, beginning at `2026.iwslt-1.11`. The corpus-wide
suite passes every integration-owned module and reports 22 expected `broader_evidence_derived`
errors across nine broader claims; reconciliation owns those stale derived lists for its later Q3
phase.

`autoregressive-codec-tts` Phase 1 batch 1 completed in exact manifest order: 20 paper entries
and 97 structured claims moved the Q3 queue from 0/64 to 20/64; 45 claims are high or medium
relevance. Exact-set, duplicate-ID, source, method-family, date, and schema checks pass.
Concept-scoped Phase 1 health passes with zero errors and zero warnings. There are 44 memberships
left; the next oldest paper is `2606.07080`.

`autoregressive-codec-tts` Phase 1 batch 2 completed in exact manifest order: 20 paper entries
and 96 structured claims moved the Q3 queue from 20/64 to 40/64; 43 claims are high or medium
relevance. Exact-set, duplicate-ID, source, method-family, date, and schema checks pass.
Concept-scoped Phase 1 health passes with zero errors and zero warnings. There are 24 memberships
left; the next oldest paper is `2603.06444`.

`autoregressive-codec-tts` Phase 1 batch 3 completed in exact manifest order: 20 paper entries
and 92 structured claims moved the Q3 queue from 40/64 to 60/64; 28 claims are high or medium
relevance. Exact-set, duplicate-ID, source, method-family, date, and schema checks pass.
Concept-scoped Phase 1 health passes with zero errors and zero warnings. There are 4 memberships
left; the next oldest paper is `2609.36287`.

`autoregressive-codec-tts` Phase 1 batch 4 completed in exact manifest order: the final 4 paper
entries and 19 structured claims moved the Q3 queue from 60/64 to exact closure at 64/64 through
`2610.00658`. The four Phase 1 batches preserved 304 claims in total, 125 at high or medium
relevance. Exact full-queue, duplicate-ID, source, method-family, date, and schema checks pass.
Concept-scoped Phase 1 health passes with zero errors and zero warnings. Phase 2 is next.

`autoregressive-codec-tts` Phase 2 completed across the full 312-paper concept graph. All 125 Q3
high- or medium-relevance claims were synthesized into the 20 existing claim clusters; no new
cluster or status transition was required. Fourteen method families received 133 Q3 memberships
across all 64 entries, leaving no Q3 entry unassigned. Three open questions and three trend notes
were added. All six existing reassessments remain open because Q3 did not meet their matched-study
or stable-subfamily triggers. Phase 2 health passes with zero errors and 3 expected historical
method-family coverage warnings, none from Q3. The next Phase 1 concept is
`self-supervised-speech`, beginning at `2026.findings-acl.1622`. The corpus-wide suite passes every
integration-owned module and remains at 22 expected `broader_evidence_derived` errors across nine
broader claims; reconciliation owns those stale derived lists for its later Q3 phase.

`self-supervised-speech` Phase 1 batch 1 completed in exact manifest order: 20 paper entries and
95 structured claims moved the Q3 queue from 0/58 to 20/58; 42 claims are high or medium
relevance. Exact-set, duplicate-ID, source, method-family, date, and schema checks pass.
Concept-scoped Phase 1 health passes with zero errors and zero warnings. There are 38 memberships
left; the next oldest paper is `2609.30975`.

`self-supervised-speech` Phase 1 batch 2 completed in exact manifest order: 20 paper entries and
94 structured claims moved the Q3 queue from 20/58 to 40/58; 57 claims are high or medium
relevance. Exact-set, duplicate-ID, source, method-family, date, and schema checks pass.
Concept-scoped Phase 1 health passes with zero errors and zero warnings. There are 18 memberships
left; the next oldest paper is `2606.21893`.

`self-supervised-speech` Phase 1 batch 3 completed in exact manifest order: the final 18 paper
entries and 80 structured claims moved the Q3 queue from 40/58 to exact closure at 58/58 through
`2609.32777`. The three Phase 1 batches preserved 269 claims in total, 125 at high or medium
relevance. Exact full-queue, duplicate-ID, source, method-family, date, and schema checks pass.
Concept-scoped Phase 1 health passes with zero errors and zero warnings. Phase 2 is next.

`self-supervised-speech` Phase 2 completed across the full 277-paper concept graph. All 125 Q3
high- or medium-relevance claims were synthesized into the 17 existing claim clusters; no new
cluster or status transition was required. Seven method families received 100 Q3 memberships
across all 58 entries, leaving no Q3 entry unassigned. Three open questions and three trend notes
were added. All three existing reassessments are overdue but remain open because Q3 did not meet
their matched-comparison, scaling-law, or stable-family-split triggers. Phase 2 health passes with
zero errors and 23 expected historical method-family coverage warnings, none from Q3. The next
Phase 1 concept is `neural-codec`, beginning at `2026.findings-acl.1622`. The corpus-wide suite
passes every integration-owned module and reports 23 expected `broader_evidence_derived` errors
across nine broader claims; reconciliation owns those stale derived lists for its later Q3 phase.

`neural-codec` Phase 2 completed across the full 367-paper concept graph. All 215 Q3 high- or
medium-relevance claims were synthesized into the 18 existing claim clusters; no new cluster or
status transition was required. Seven method families received 130 Q3 memberships across all 57
entries, leaving no Q3 entry unassigned. Three open questions and three trend notes were added.
All four existing reassessments are overdue but remain open because Q3 did not meet their shared
benchmark, matched-family, independent-reproduction, or task-specific disentanglement triggers.
Phase 2 health passes with zero errors and 23 expected historical method-family coverage warnings,
none from Q3. The next Phase 1 concept is `speech-to-speech`, beginning at
`2026.dravidianlangtech-1.3`. The corpus-wide suite passes every integration-owned module and
reports 23 expected `broader_evidence_derived` errors across nine broader claims; reconciliation
owns those stale derived lists for its later Q3 phase.

`speech-to-speech` Phase 1 batch 1 completed in exact manifest order: 20 paper entries and 96
structured claims moved the Q3 queue from 0/51 to 20/51; 90 claims are high or medium relevance.
Exact-set, duplicate-ID, source, method-family, date, and schema checks pass. Concept-scoped Phase
1 health passes with zero errors and zero warnings. There are 31 memberships left; the next oldest
paper is `2608.13831`.

`speech-to-speech` Phase 1 batch 2 completed in exact manifest order: 20 paper entries and 97
structured claims moved the Q3 queue from 20/51 to 40/51; 84 claims are high or medium relevance.
Exact-set, duplicate-ID, source, method-family, date, and schema checks pass. Concept-scoped Phase
1 health passes with zero errors and zero warnings. There are 11 memberships left; the next oldest
paper is `2606.12902`.

`speech-to-speech` Phase 1 batch 3 completed in exact manifest order: the final 11 paper entries
and 49 structured claims moved the Q3 queue from 40/51 to exact closure at 51/51 through
`2609.40198`. The three Phase 1 batches preserved 242 claims in total, 219 at high or medium
relevance. Exact full-queue, duplicate-ID, source, method-family, date, and schema checks pass.
Concept-scoped Phase 1 health passes with zero errors and zero warnings. Phase 2 is next.

`speech-to-speech` Phase 2 completed across the full 202-paper concept graph. All 219 Q3 high- or
medium-relevance claims were synthesized into 20 existing and two new claim clusters. The new
clusters capture cross-stream interference in joint speech/text/multimodal generation and
audio-interface-specific security failures. Nine method families received 156 Q3 memberships
across all 51 entries, leaving no Q3 entry unassigned. Three open questions and three trend notes
were added. All six existing reassessments remain open because their recorded triggers were not
met; four are overdue. Phase 2 health passes with zero errors and 37 expected historical
method-family coverage warnings, none from Q3. The next Phase 1 concept is `multilingual-tts`,
beginning at `2606.07240`. The corpus-wide suite passes every integration-owned module and reports
25 expected `broader_evidence_derived` errors across ten broader claims; reconciliation owns those
stale derived lists for its later Q3 phase.

`multilingual-tts` Phase 1 batch 1 completed in exact manifest order: 20 paper entries and 98
claims moved the Q3 queue from 0/48 to 20/48; 36 claims are high or medium relevance. Exact-set,
duplicate-ID, source, method-family, date, and schema checks pass. Concept-scoped Phase 1 health
passes with zero errors and zero warnings. There are 28 memberships left; the next oldest paper is
`2608.24168`.

`multilingual-tts` Phase 1 batch 2 completed in exact manifest order: 20 paper entries and 97
claims moved the Q3 queue from 20/48 to 40/48; 40 claims are high or medium relevance. Exact-set,
duplicate-ID, source, method-family, date, and schema checks pass. Concept-scoped Phase 1 health
passes with zero errors and zero warnings. There are 8 memberships left; the next oldest paper is
`interspeech-2026-1069`.

`multilingual-tts` Phase 1 batch 3 completed in exact manifest order: the final 8 paper entries and
38 claims moved the Q3 queue from 40/48 to exact closure at 48/48 through `2609.38658`. The three
Phase 1 batches preserved 233 claims in total, 93 at high or medium relevance. Exact full-queue,
duplicate-ID, source, method-family, date, and schema checks pass. Concept-scoped Phase 1 health
passes with zero errors and zero warnings. Phase 2 is next.

`multilingual-tts` Phase 2 completed across the full 199-paper concept graph. All 93 Q3 high- or
medium-relevance claims were synthesized into the 20 existing claim clusters; no new cluster or
status transition was required. Seven method families received 86 Q3 memberships across 46
architecture-specified entries. The two Q3 evaluation-only entries remain intentionally
unassigned. Three open questions and three trend notes were added. All eight existing
reassessments remain open because Q3 did not meet their matched-study or independent-replication
triggers; five are overdue. Phase 2 health passes with zero errors and 14 expected method-family
coverage warnings, two from Q3. The next Phase 1 concept is `emotion-synthesis`, beginning at
`2607.00946`. The corpus-wide suite passes every integration-owned module and remains at 25
expected `broader_evidence_derived` errors across ten broader claims; reconciliation owns those
stale derived lists for its later Q3 phase.

`emotion-synthesis` Phase 1 batch 1 completed in exact manifest order: 20 paper entries and 97
claims moved the Q3 queue from 0/47 to 20/47; 66 claims are high or medium relevance. Exact-set,
duplicate-ID, source, method-family, date, and schema checks pass. Concept-scoped Phase 1 health
passes with zero errors and zero warnings. There are 27 memberships left; the next oldest paper is
`2608.30325`.

`emotion-synthesis` Phase 1 batch 2 completed in exact manifest order: 20 paper entries and 89
claims moved the Q3 queue from 20/47 to 40/47; 51 claims are high or medium relevance. Exact-set,
duplicate-ID, source, method-family, date, and schema checks pass. Concept-scoped Phase 1 health
passes with zero errors and zero warnings. There are 7 memberships left; the next oldest paper is
`interspeech-2026-1613`.

`emotion-synthesis` Phase 1 batch 3 completed in exact manifest order: the final 7 paper entries
and 31 claims moved the Q3 queue from 40/47 to exact closure at 47/47 through `2609.38157`. The
three Phase 1 batches preserved 217 claims in total, 142 at high or medium relevance. Exact
full-queue, duplicate-ID, source, method-family, date, and schema checks pass. Concept-scoped Phase
1 health passes with zero errors and zero warnings. Phase 2 is next.

`emotion-synthesis` Phase 2 completed across the full 186-paper concept graph. All 142 Q3 high- or
medium-relevance claims were synthesized into the 19 existing claim clusters; no new cluster or
status transition was required. Seven method families received 67 Q3 memberships across 41
architecture-specified entries. Six Q3 evaluation or architecture-unspecified entries remain
intentionally unassigned. Three open questions and three trend notes were added. All four existing
reassessments are overdue but remain open because Q3 did not meet their matched multidimensional,
multilingual, or factorial-listener triggers. Phase 2 health passes with zero errors and 31
expected method-family coverage warnings, six from Q3. The next Phase 1 concept is `rlhf-speech`,
beginning at `2606.07240`. The corpus-wide suite passes every integration-owned module and remains
at 25 expected `broader_evidence_derived` errors across ten broader claims; reconciliation owns
those stale derived lists for its later Q3 phase.

`rlhf-speech` Phase 1 batch 1 completed in exact manifest order: 20 paper entries and 100 claims
moved the Q3 queue from 0/39 to 20/39; 61 claims are high or medium relevance. Exact-set,
duplicate-ID, source, method-family, date, and schema checks pass. Concept-scoped Phase 1 health
passes with zero errors and zero warnings. There are 19 memberships left; the next oldest paper is
`2609.24163`.

`rlhf-speech` Phase 1 batch 2 completed in exact manifest order: the final 19 paper entries and 91
claims moved the Q3 queue from 20/39 to exact closure at 39/39 through `2609.39088`. The two Phase
1 batches preserved 191 claims in total, 115 at high or medium relevance. Exact full-queue,
duplicate-ID, source, method-family, date, and schema checks pass. Concept-scoped Phase 1 health
passes with zero errors and zero warnings. Phase 2 is next.

`rlhf-speech` Phase 2 completed across the full 116-paper concept graph. All 115 Q3 high- or
medium-relevance claims were synthesized into 18 of the 22 existing claim clusters; no new cluster
or status transition was required. Six method families received 59 Q3 memberships across 38
entries. The one unassigned Q3 entry is a low-relevance general flow and editing system whose
alignment details do not contribute relevant evidence here. Three open questions and three trend
notes were added. Both trigger-specific reassessments remain open because Q3 did not meet either
trigger; the intrinsic-reward item is overdue. Phase 2 health passes with zero errors and eight
expected method-family coverage warnings, one from Q3. The next Phase 1 concept is
`prosody-control`, beginning at `2026.findings-acl.570`. The corpus-wide suite passes every
integration-owned module and reports 26 expected `broader_evidence_derived` errors across ten
broader claims; reconciliation owns those stale derived lists for its later Q3 phase.

`prosody-control` Phase 1 batch 1 completed in exact manifest order: 20 paper entries and 94 claims
moved the Q3 queue from 0/38 to 20/38; 71 claims are high or medium relevance. Exact-set,
duplicate-ID, source, method-family, date, and schema checks pass. Concept-scoped Phase 1 health
passes with zero errors and zero warnings. There are 18 memberships left; the next oldest paper is
`2606.15266`.

`prosody-control` Phase 1 batch 2 completed in exact manifest order: the final 18 paper entries and
80 claims moved the Q3 queue from 20/38 to exact closure at 38/38 through `2610.00735`. The two
Phase 1 batches preserved 174 claims in total, 140 at high or medium relevance. Exact full-queue,
duplicate-ID, source, method-family, date, and schema checks pass. Concept-scoped Phase 1 health
passes with zero errors and zero warnings. Phase 2 is next.

`prosody-control` Phase 2 completed across the full 184-paper concept graph. All 140 Q3 high- or
medium-relevance claims were synthesized into 19 existing and two new emerging claim clusters.
The new clusters capture the utility–privacy trade-off from retaining prosody and inference-time
control through internal activation steering. Reward-guided post-training moved from emerging to
strongly supported. Fifteen method families received 144 Q3 memberships across all 38 entries,
leaving no Q3 entry unassigned. Three open questions and three trend notes were added. All seven
existing reassessments are overdue but remain open because Q3 did not meet their matched-study,
validated-benchmark, stable-subgroup, or independent-replication triggers. Phase 2 health passes
with zero errors and 13 expected historical method-family coverage warnings, none from Q3. The
next Phase 1 concept is `instruction-conditioned-tts`, beginning at `2026.findings-acl.940`. The
corpus-wide suite passes every integration-owned module and remains at 26 expected
`broader_evidence_derived` errors across ten broader claims; reconciliation owns those stale
derived lists for its later Q3 phase.

`instruction-conditioned-tts` Phase 1 batch 1 completed in exact manifest order: 20 paper entries
and 97 claims moved the Q3 queue from 0/36 to 20/36; 77 claims are high or medium relevance.
Exact-set, duplicate-ID, source, method-family, date, and schema checks pass. Concept-scoped Phase
1 health passes with zero errors and zero warnings. There are 16 memberships left; the next oldest
paper is `2609.25707`.

`instruction-conditioned-tts` Phase 1 batch 2 completed in exact manifest order: the final 16
paper entries and 75 claims moved the Q3 queue from 20/36 to exact closure at 36/36 through
`2610.08834`. The two Phase 1 batches preserved 172 claims in total, 142 at high or medium
relevance. Exact full-queue, duplicate-ID, source, method-family, date, and schema checks pass.
Concept-scoped Phase 1 health passes with zero errors and zero warnings. Phase 2 is next.

`instruction-conditioned-tts` Phase 2 completed across the full 114-paper concept graph. All 142
Q3 high- or medium-relevance claims were synthesized into 14 existing and one new strongly
supported claim cluster. The new cluster establishes preference and reward post-training for
instruction adherence when quality, intelligibility, and identity are constrained. Ten method
families received 123 Q3 memberships across all 36 entries, including a new preference- and
reward-optimized family; no Q3 entry remains unassigned. Three open questions and three trend
notes were added. All four existing reassessments are overdue but remain open because Q3 did not
meet their multilingual-benchmark, cross-model bias, matched-conditioning, or factorial-data
triggers. Phase 2 health passes with zero errors and three expected historical method-family
coverage warnings, none from Q3. The next Phase 1 concept is `voice-conversion`, beginning at
`2607.03985`. The corpus-wide suite passes every integration-owned module and remains at 26
expected `broader_evidence_derived` errors across ten broader claims; reconciliation owns those
stale derived lists for its later Q3 phase.

`voice-conversion` Phase 1 batch 1 completed in exact manifest order: 20 paper entries and 89
claims moved the Q3 queue from 0/31 to 20/31; 66 claims are high or medium relevance. Exact-set,
duplicate-ID, source, method-family, date, and schema checks pass. Concept-scoped Phase 1 health
passes with zero errors and zero warnings. There are 11 memberships left; the next oldest paper is
`interspeech-2026-0048`.

`voice-conversion` Phase 1 batch 2 completed in exact manifest order: the final 11 paper entries
and 49 claims moved the Q3 queue from 20/31 to exact closure at 31/31 through `2610.00662`. The two
Phase 1 batches preserved 138 claims in total, 106 at high or medium relevance. Exact full-queue,
duplicate-ID, source, method-family, date, and schema checks pass. Concept-scoped Phase 1 health
passes with zero errors and zero warnings. Phase 2 is next.

`voice-conversion` Phase 2 completed across the full 175-paper concept graph. All 106 Q3 high- or
medium-relevance claims were synthesized into 19 existing and two new claim clusters. A strongly
supported cluster captures the need for domain-specific restoration or adaptation in pathological
speech; an emerging cluster records the poor cross-model transfer of anti-cloning perturbations.
Seven method families received 51 Q3 memberships across 28 entries. Three Q3 clinical, streaming,
or protection papers omit a generator architecture and remain intentionally unassigned. Three open
questions and three trend notes were added. All five existing reassessments are overdue but remain
open because Q3 did not meet their matched-evaluation, shared-benchmark, stable-subfamily,
balanced-multilingual, or cross-domain adaptive-attacker triggers. Phase 2 health passes with zero
errors and 19 expected method-family coverage warnings, three from Q3. The next Phase 1 concept is
`diffusion-tts`, beginning at `2604.26136`. The corpus-wide suite passes every integration-owned
module and reports 28 expected `broader_evidence_derived` errors across all 11 broader claims;
reconciliation owns those stale derived lists for its later Q3 phase.

`diffusion-tts` Phase 1 batch 1 completed in exact manifest order: 20 paper entries and 92 claims
moved the Q3 queue from 0/30 to 20/30; 28 claims are high or medium relevance. Exact-set,
duplicate-ID, source, method-family, date, and schema checks pass. Concept-scoped Phase 1 health
passes with zero errors and zero warnings. There are 10 memberships left; the next oldest paper is
`2608.00998`.

`diffusion-tts` Phase 1 batch 2 completed in exact manifest order: the final 10 paper entries and
45 claims moved the Q3 queue from 20/30 to exact closure at 30/30 through `2609.38658`. The two
Phase 1 batches preserved 137 claims in total, 42 at high or medium relevance. Exact full-queue,
duplicate-ID, source, method-family, date, and schema checks pass. Concept-scoped Phase 1 health
passes with zero errors and zero warnings. Phase 2 is next.

`diffusion-tts` Phase 2 completed across the full 104-paper concept graph. All 42 Q3 high- or
medium-relevance claims were synthesized into 14 existing claim clusters; no new cluster or status
transition was required. Seven method families received 66 Q3 memberships across all 30 entries,
leaving no Q3 entry unassigned. Three open questions and three trend notes were added. There is no
reassessment queue. Phase 2 health passes with zero errors and eight expected historical
method-family coverage warnings, none from Q3. The next Phase 1 concept is `gan-vocoder`, beginning
at `2026.americasnlp-6.1`. The corpus-wide suite passes every integration-owned module and remains
at 28 expected `broader_evidence_derived` errors across all 11 broader claims; reconciliation owns
those stale derived lists for its later Q3 phase.

`gan-vocoder` Phase 1 batch 1 completed in exact manifest order: 20 paper entries and 91 claims
moved the Q3 queue from 0/30 to 20/30; 28 claims are high or medium relevance. Exact-set,
duplicate-ID, source, method-family, date, and schema checks pass. Concept-scoped Phase 1 health
passes with zero errors and zero warnings. There are 10 memberships left; the next oldest paper is
`2607.04515`.

`gan-vocoder` Phase 1 batch 2 completed in exact manifest order: the final 10 paper entries and 39
claims moved the Q3 queue from 20/30 to exact closure at 30/30 through `interspeech-2026-2304`.
The two Phase 1 batches preserved 130 claims in total, 39 at high or medium relevance. Exact
full-queue, duplicate-ID, source, method-family, date, and schema checks pass. Concept-scoped Phase
1 health passes with zero errors and zero warnings. Phase 2 is next.

`gan-vocoder` Phase 2 completed across the full 147-paper concept graph. All 39 Q3 high- or
medium-relevance claims were synthesized into 14 existing claim clusters; no new cluster or status
transition was required. Seven method families received 59 Q3 memberships across all 30 entries,
leaving no Q3 entry unassigned. Three open questions and three trend notes were added. All five
existing reassessments are overdue but remain open because Q3 did not meet their matched-latency,
GAN-free phase, calibrated-metric, one-step-alternative, or controlled-data-diversity triggers.
Phase 2 health passes with zero errors and four expected historical method-family coverage
warnings, none from Q3. The next Phase 1 concept is `disentanglement`, beginning at `2601.03632`.
The corpus-wide suite passes every integration-owned module and remains at 28 expected
`broader_evidence_derived` errors across all 11 broader claims; reconciliation owns those stale
derived lists for its later Q3 phase.

`disentanglement` Phase 1 batch 1 completed in exact manifest order: 20 paper entries and 94 claims
moved the Q3 queue from 0/25 to 20/25; 37 claims are high or medium relevance. Exact-set,
duplicate-ID, source, method-family, date, and schema checks pass. Concept-scoped Phase 1 health
passes with zero errors and zero warnings. There are five memberships left; the next oldest paper
is `2607.19033`.

`disentanglement` Phase 1 batch 2 completed in exact manifest order: the final five paper entries
and 22 claims moved the Q3 queue from 20/25 to exact closure at 25/25 through `2610.00735`. The two
Phase 1 batches preserved 116 claims in total, 40 at high or medium relevance. Exact full-queue,
duplicate-ID, source, method-family, date, and schema checks pass. Concept-scoped Phase 1 health
passes with zero errors and zero warnings. Phase 2 is next.

`disentanglement` Phase 2 completed across the full 166-paper concept graph. All 40 Q3 high- or
medium-relevance claims were synthesized into 19 of 20 existing claim clusters; no new cluster was
needed. Codec-domain replications showing that reconstruction, predictability, and compressibility
do not certify factor separation promoted objective-metric disagreement from emerging to strongly
supported. Nine method families received 34 Q3 memberships across 20 entries. Five Q3 evaluation,
peripheral, or low-relevance entries remain intentionally unassigned. Three open questions and
three trend notes were added. Four trigger-specific reassessments remain open, two overdue; the
metric reassessment was updated after its trigger was met. Phase 2 health passes with zero errors
and 21 expected method-family coverage warnings, five from Q3. The exact audit confirms the first
18 concepts at full manifest closure and Phase 1 at 1,078/1,160 overall. The next Phase 1 concept
is `streaming-tts`, beginning at `2026.findings-acl.199`. The corpus-wide suite passes every
integration-owned module and remains at 28 expected `broader_evidence_derived` errors across all
11 broader claims; reconciliation owns those stale derived lists for its later Q3 phase.

`streaming-tts` Phase 1 batch 1 completed in exact manifest order: 20 paper entries and 93 claims
moved the Q3 queue from 0/24 to 20/24; 57 claims are high or medium relevance. Exact-set,
duplicate-ID, source, method-family, date, and schema checks pass. Concept-scoped Phase 1 health
passes with zero errors and zero warnings. There are four memberships left; the next oldest paper
is `2606.21882`.

`streaming-tts` Phase 1 batch 2 completed in exact manifest order: the final four paper entries and
17 claims moved the Q3 queue from 20/24 to exact closure at 24/24 through `2609.37007`. The two
Phase 1 batches preserved 110 claims in total, 69 at high or medium relevance. Exact full-queue,
duplicate-ID, source, method-family, date, and schema checks pass. Concept-scoped Phase 1 health
passes with zero errors and zero warnings. Phase 2 is next.

`streaming-tts` Phase 2 completed across the full 125-paper concept graph. All 69 Q3 high- or
medium-relevance claims were synthesized into 19 of 20 existing claim clusters; no cluster status
transition was required. Six method families received 43 Q3 memberships across all 24 entries,
including a new two-paper block-diffusion streaming family. Three open questions and three trend
notes were added. All five trigger-specific reassessments remain open and overdue because Q3 did
not provide matched end-to-end hardware and listener studies, controlled speech-versus-text
reasoning parity, broad causal-codec perceptual parity, standardized duplex capability levels, or
one-step continuous-decoder parity. Phase 2 health passes with zero errors and four expected
historical method-family coverage warnings, none from Q3. Phase 1 is 1,102/1,160 overall, with 58
memberships remaining. The next Phase 1 concept is `fine-tuning`, beginning at `2607.04515`.
The corpus-wide suite passes every integration-owned module and remains at 28 expected
`broader_evidence_derived` errors across all 11 broader claims; reconciliation owns those stale
derived lists for its later Q3 phase.

`fine-tuning` Phase 1 completed in one exact-manifest batch: 18 paper entries and 83 claims moved
the Q3 queue from 0/18 to exact closure at 18/18 through `2610.00658`; 62 claims are high or medium
relevance and every claim has an explicit source. Exact full-queue, duplicate-ID, source,
method-family, date, and schema checks pass. Concept-scoped Phase 1 health passes with zero errors
and zero warnings. Phase 2 is next.

`fine-tuning` Phase 2 completed across the full 21-paper concept graph. All 62 Q3 high- or
medium-relevance claims were synthesized into three of four existing and eight new claim clusters.
Seven new clusters are strongly supported across pretrained low-resource adaptation, data quality
and coverage, preference and reward post-training, synthetic supervision, staged tuning,
deployment match, and specialization trade-offs; domain-specific adaptation for atypical speech
is emerging. Five method families received 28 Q3 memberships across 16 entries. Two low-relevance
Q3 instruction-editing and anti-cloning papers remain intentionally unassigned. Three open
questions and three trend notes were added. Both existing reassessments remain open and overdue:
Q3 broadened adapter and cross-lingual evidence but did not provide matched adaptation budgets or
a controlled speaker-diversity ablation. Phase 2 health passes with zero errors and three expected
method-family coverage warnings, two from Q3. Phase 1 is 1,120/1,160 overall, with 40 memberships
remaining. The next Phase 1 concept is `speaker-adaptation`, beginning at `2606.31947`.
The corpus-wide suite passes every integration-owned module and remains at 28 expected
`broader_evidence_derived` errors across all 11 broader claims; reconciliation owns those stale
derived lists for its later Q3 phase.

`speaker-adaptation` Phase 1 completed in one exact-manifest batch: 14 paper entries and 69 claims
moved the Q3 queue from 0/14 to exact closure at 14/14 through `interspeech-2026-2481`; 49 claims
are high or medium relevance and every claim has an explicit source. Exact full-queue,
duplicate-ID, source, method-family, date, and schema checks pass. Concept-scoped Phase 1 health
passes with zero errors and zero warnings. Phase 2 is next.

`speaker-adaptation` Phase 2 completed across the full 130-paper concept graph. All 49 Q3 high- or
medium-relevance claims were synthesized into 13 existing and two new emerging claim clusters.
Recording-specific memorization after speaker fine-tuning and synthetic target-speech adaptation
bounded by teacher identity quality are the new findings. Automatic-metric disagreement moved
from emerging to strongly supported after Q3 replicated distinct failures across source identity,
voice stability, multi-speaker purity, spoof-aware evaluation, and listener naturalness. Seven
method families received 15 Q3 memberships across 12 entries. Two low-relevance Q3 expressive-data
and distillation papers remain intentionally unassigned. Three open questions and three trend
notes were added. Five reassessments remain open; four are overdue, while the metric-validity item
was updated after promotion. Phase 2 health passes with zero errors and 15 expected method-family
coverage warnings, two from Q3. Phase 1 is 1,134/1,160 overall, with 26 memberships remaining.
The next Phase 1 concept is `transformer-enc-dec-tts`, beginning at `2026.americasnlp-6.1`.
The corpus-wide suite passes every integration-owned module and remains at 28 expected
`broader_evidence_derived` errors across all 11 broader claims; reconciliation owns those stale
derived lists for its later Q3 phase.

`transformer-enc-dec-tts` Phase 1 completed in one exact-manifest batch: 14 paper entries and 64
claims moved the Q3 queue from 0/14 to exact closure at 14/14 through `interspeech-2026-3088`; 61
claims are high or medium relevance and every claim has an explicit source. Exact full-queue,
duplicate-ID, source, method-family, date, and schema checks pass. Concept-scoped Phase 1 health
passes with zero errors and zero warnings. Phase 2 is next.

`transformer-enc-dec-tts` Phase 2 completed across the full 60-paper concept graph. All 61 Q3
high- or medium-relevance claims were synthesized into 13 existing and five new emerging claim
clusters. The new findings cover progress-normalized duration and long-form control, shared
cross-lingual phonology, local time-frequency losses, unseen-phoneme transfer limits, and
synthetic-teacher speaker adaptation. Seven method families received 24 Q3 memberships across all
14 entries. Three open questions and three trend notes were added. All five reassessments remain
open and overdue because Q3 did not satisfy their controlled multilingual, duration-source,
cross-language SSL, or end-to-end hardware triggers. Phase 2 health passes with zero errors and
three historical method-family coverage warnings, none from Q3. Phase 1 is 1,148/1,160 overall,
with 12 memberships remaining. The final Phase 1 concept is `singing`, beginning at `2606.01677`.

`singing` Phase 1 completed in one exact-manifest batch: 12 paper entries and 59 claims moved the
Q3 queue from 0/12 to exact closure at 12/12 through `interspeech-2026-2090`; 57 claims are high or
medium relevance and every claim has an explicit source. Exact full-queue, duplicate-ID, source,
method-family, date, and schema checks pass. Concept-scoped Phase 1 health passes with zero errors
and zero warnings. This closes Phase 1 at exactly 1,160/1,160 memberships. Phase 2 is next.

`singing` Phase 2 completed across the full 40-paper concept graph. All 57 Q3 high- or
medium-relevance claims were synthesized into 17 existing and five new emerging claim clusters.
Unified speech-singing training and multi-objective reinforcement learning moved to strongly
supported. Five new findings cover melodic singing-codec priors, continuous-latent autoregression,
joint vocal-accompaniment generation, generalist instruction-model trade-offs, and genre-specific
training. One new autoregressive singing family brings the graph to six families; they received 22
Q3 memberships across 11 entries. The architecture-unspecified genre benchmark remains
intentionally unassigned. Three open questions and three trend notes were added. Five
reassessments remain open; the shared-training and metric-validity items were updated after their
stronger Q3 evidence, while three remain overdue. Phase 2 health passes with zero errors and four
method-family coverage warnings, one from the intentionally unassigned Q3 benchmark. Concept
integration is complete across all 23 concepts and all 1,160 frozen-manifest memberships.
The corpus-wide suite passes integration and rendering. Reconciliation remains at the expected 28
`broader_evidence_derived` errors across all 11 broader claims; the reviewed reconciliation stage
owns those stale derived lists next.

## Final review and publication checkpoint

On December 25 the owner completed the final theme. The review covered all eight themes. Of 6,223 candidates,
1,434 were accepted and 4,789 rejected. None were pending or deferred. All accepted targets
resolve to approved records. The registry has 1,007 human-approved direct links, 15 proposed
links and 11 approved broader claims. The 15 proposals have no publication authority.

The published snapshot `2026-Q3` covers 941 baseline and 377 activity papers (1,318 distinct
papers, 5,073 memberships, 505 claims and 11 broader conclusions). The finalized run and
published snapshot validate against the report with all 25 citations accounted for.
Snapshot digest: `sha256:0a38bd9a89e51add23fa11a4bd9c9be5f922f5959f8346e179a50d0b7f40e293`.
The merged survey explains the difference of one from Q2. The snapshot resolves the confirmed
duplicate pointer. Raw graphs still contain 5,078 entries and the source correction stays queued.
The report commit is `01a6cd2`. The reader log is in content `log.md`.

On December 28 the closeout compared the exact (concept, paper) set with the frozen manifest.
All 1,160 pairs matched across 23 Phase 2 graphs. No missing or extra entries. The four
intentionally unassigned papers remain outside the concept evidence. Four later Q3 discoveries
(`2609.26255`, `2610.00063`, `2610.06057`, `2612.28076`) are separate under the December 18 decision in
`BACKLOG.md`. The ID-level check matched all 1,678 catalog rows to 1,678 pages without duplicates.
All three homepage counts agree. The corpus summary found 1,717 parsed active records, including
30 accepted Q4 papers. Both logs retain later ingestion through #195.

Merged content main `6caab6f` into the integration checkout, preserved both sides of the
log and used the later paper counts. Content main then advanced to `a797b3c` and was
pushed. The integration branch stayed local. Infrastructure retained the ingestion changes from
main and points its wiki submodule at the published content. The explicit health run passed
all modules with zero errors and 1,930 warnings (1,158 ingestion, 491 integration, 279 metadata
and two reconciliation). The active ingestion worktrees remain separate.

Runtime: codex | provider: openai | model: gpt-5 | trigger: quarterly-integration
