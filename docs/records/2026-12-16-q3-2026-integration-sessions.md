# Q3 2026 Integration Session

- **Opened:** 2026-12-16
- **Status:** Bootstrapped. Dedicated worktrees exist and the starting health baseline passes; canonical-date preflight and the tracked manifest freeze are still pending.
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
`2606.22009`. Their empty assignments must be confirmed during canonical-date preflight rather
than silently converted into concept memberships.

### Proposed concept order

This largest-queue-first order is a preview and requires approval before the manifest is frozen.
Within each concept, Phase 1 remains oldest-first in batches of at most 20.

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
  --output /tmp/2026-Q3-integration-preview.json
```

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

## Gates before Phase 1

1. Reconfirm both worktrees are clean and still contain the recorded starting commits.
2. Complete canonical-date preflight against the quarter-close venue record, including the 19
   accepted-but-unverified Q3 pages and the four intentionally unassigned pages.
3. Decide whether the separate corrective queue runs before Q3 Phase 1 or after Q3 publication;
   do not fold it into the quarter manifest.
4. Generate the tracked Q3 manifest twice, verify byte identity, record its file and embedded
   digests, and approve the concept order.
5. Only then begin Phase 1 with the first oldest-first `subjective-evaluation` batch.

## Session log

Bootstrap completed: dedicated worktrees created, full health baseline passed, and two temporary
manifest previews matched exactly. No claim YAML, reconciliation state, rendered page, snapshot,
or report was changed. The Q3 manifest is not yet frozen and Phase 1 has not started.
