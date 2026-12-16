# Q3 2026 Ingest Session

Document type: archived operational record
Archived: 2026-12-16 (moved from infra root `Q3_2026_INGESTION_SESSIONS.md`)
Superseded by: `Q4_2026_INGESTION_SESSIONS.md` (infra root), which carries forward the scope
precedents and Q4 next steps without the per-session narrative log.

This file is kept as a historical record only: the full session-by-session log of the Q3 2026
chronological ingest (sweep closed 2026-12-14, 395 pages; 381 remain in Q3 after the 2026-12-16
quarter-close venue check moved 14 to Q4), the Manual Verification Queue decisions, the 2026-12-16
quarter close (venue check and 2026Q3 citation-discovery refresh) and the CD-10/CD-11 discovery
ingest. For the current procedure see `docs/ingest-protocol.md`; for current state see `STATUS.md`
and the Q4 session doc.

---

**Date:** 2026-11-01
**Goal:** Ingest all accepted Q3 2026 (July to September 2026) papers into the wiki.

Bootstrapped from `docs/records/2026-11-01-q2-2026-ingestion-sessions.md`, which holds the full
session-by-session Q2 2026 log (sweep closed 2026-10-31). This file carries forward the scope
precedents and gaps without the historical narrative. The procedure (cadence, per-paper cleanup and
QC, commit workflow) is canonical in `docs/ingest-protocol.md`.

---

## Scope

By canonical `published_date` (2026-07-01 to 2026-09-30) as of 2026-11-07:

| Month | Accepted | Ingested | Rejected | Total |
|-------|----------|----------|----------|-------|
| July 2026 | 69 | 0 | 38 | 107 |
| August 2026 | 50 | 0 | 8 | 58 |
| September 2026 | 245 | 34 | 183 | 462 |
| **Total** | **364** | **34** | **229** | **627** |

September is mostly Interspeech 2026 (proceedings date 2026-09-27, first conference day). The 34
ingested pages are arXiv records re-dated to the proceedings date (32 on 2026-10-26, 2 on
2026-11-01). Rejections include the 109 ISCA records and 13 arXiv preprints marked as duplicates.

Accepted papers by source, and download/parse status (every accepted Q3 record now has a PDF):

| Source | Accepted | Parsed | PDF, not parsed |
|--------|---------:|-------:|----------------:|
| Interspeech 2026, ISCA records | 70 | 13 | 57 |
| Interspeech 2026, arXiv records (re-dated) | 65 | 65 | 0 |
| arXiv | 191 | 168 | 23 |
| ACL 2026 | 27 | 27 | 0 |
| Workshops | 9 | 9 | 0 |
| ICML 2026 | 2 | 2 | 0 |
| **Total** | **364** | **284** | **80** |

Not yet in scope: the two Q2-held papers `2606.12940` (ICML 2026) and `2606.13006` (IJCAI 2026),
which move to Q3 under the peer-reviewed-version rule. Q2 also gained one accepted paper on
2026-11-07, `2608.26146` (Vagdhenu, PDF downloaded, not parsed), when its real v1 date (28 Jun 2026)
replaced the fetch-time version date.

**Fetch coverage gaps (pre-flight):**

- **arXiv:** fetched through 2026-09-30 (top-up 2026-11-07, see Session Log). Q3 is complete for
  cs.SD, eess.AS and cs.CL.
- **Interspeech 2026:** fetched from ISCA 2026-11-01 (complete; see Session Log).
- **ICASSP, ASRU, SLT:** no fetcher (`BACKLOG.md`, Infrastructure). ICASSP 2026 is Q2 by its
  conference date (2026-05-03) in any case.
- **ACL 2026:** main track and workshops fetched 2026-08-23. EMNLP 2026 (October) is Q4.

---

## Next Session — Resume Here

**2026-12-16 (later): 2026Q3 citation-discovery papers ingested, CD-10 and CD-11, 7 pages (corpus
1,457).** Pre-flight switched Glow-TTS and StyleTTS 2 (NeurIPS), kNN-VC and SUPERB (ISCA) and MMS (JMLR,
month-only date set to 2024-03-01) to their peer-reviewed PDFs; InstructTTS (TASLP) and DNSMOS P.835
(ICASSP 2022) keep arXiv text with venue links and the italic note. Queue resolved by the user: Glow-TTS
takes `transformer-enc-dec` / `transformer-enc-dec-tts` and loses `prosody-control` (plot-only controls);
MMS takes `multilingual-tts` (language-coverage exception); StyleTTS 2 and MMS stay `high`. All three
recorded in protocol section 6. These pages date 2020-2024 and wait for a catch-up integration with the
2025Q3-2026Q2 discovery pages (`BACKLOG.md`). **Next: the 24 Q4 2026 papers, or Q3 integration.** Merged with the
Q2 integration stream's release on main; site bumped to content `931571d` at session close (site
`5e42586`), publishing the Q2 synthesis and this session's ingest work together.

**2026-12-16: Q3 quarter-close venue check done (protocol section 10 step 3).** 177 flagged pages;
16 migrated with `migrate_peer_reviewed_versions.py` (`docs/records/2026-12-16-q3-venue-check.yaml`):
14 Q3 -> Q4 (13 EMNLP 2026 from the Anthology XML, incl. retitled FlexiSLM; TokenMapper AACL-IJCNLP 2026
Findings) and 2 re-dated within Q3 (MeloCodec ICME 2026-07-06, Revisiting Vocos IWAENC 2026-09-07);
stale acceptance sentences removed from 11 pages. 19 accepted-unverified (9 SLT, 4 NCMMSC, 3 ISCSLP,
2 APSIPA 2026, 1 ECCV workshop) keep their arXiv date in Q3: **user decision, the quarter close does
not wait for unverifiable acceptances**; a yearly venue sweep adds venues later (`BACKLOG.md`).
DuplexGen `2608.16053` is not the EMNLP paper of that name (BACKLOG corrected). Q3 2026: 381 ingested;
Q4 2026: 14 ingested, 24 accepted. **Citation-discovery refresh for 2026Q3 done the same day**
(`docs/records/2026-12-16-discovery-quarterly-top100-2026Q3.md`): index rebuilt (6 fuzzy candidates, none
real), 7 not in the corpus, user approved all (Tier 1 Glow-TTS, InstructTTS, MMS, kNN-VC, StyleTTS 2;
Tier 2 SUPERB, DNSMOS P.835), fetched with the generalized `citation_discovery_fetch.py`, downloaded and
parsed. **Q3 quarter close complete; Q3 is ready for integration.** Next: ingest the 7 discovery papers
(pre-flight each for its peer-reviewed version first) or the 24 Q4 2026 papers; user picks the stream.

**2026-12-14: Q3 ingestion complete. Q3-b66 to Q3-b73 done, 41 pages (#256-#296),** all pre-flighted
this session (25 + 5 + 11). Q3 2026: 395 ingested, 0 accepted, 241 rejected. Q4 2026: 24 accepted.
Corpus 1,450 pages. DiaMoE-TTS `interspeech-2026-2447` recorded as the Interspeech version of ingested
`2509.22727` (duplicate, rejected; page gained the ISCA link and italic note; user). Queue resolved (8
items, no page changes). **Next: Q3 quarter close (protocol section 10):** citation-discovery refresh
for 2026Q3, the venue check over Q3 pages absent from claim YAMLs, then STATUS.md marks Q3 ingest
complete. Pending acceptance to watch: Silence-the-Mimic `2610.00662` (IEEE SLT 2026, 13-16 December
2026; proceedings not yet published). EMNLP 2026 fetch still pending (`BACKLOG.md`). Standing block
`q3_base_1214.md` (infra ee8f286). Site bumped to content `30cab8a` at session close (site
`621d693`).

**2026-12-13: Q3-b59 to Q3-b65 done, 35 pages (#221-#255),** over 2026-12-12 and 2026-12-13, all
pre-flighted this session (25 + 10). Q3 2026: 354 ingested, 42 accepted (all parsed), 240 rejected.
Q4 2026: 24 accepted. Corpus 1,409 pages. Queue resolved (17 items, 11 changes); new user principle:
an empty `related_concepts` signals a tag-inventory gap, so tag the closest concept (protocol section 6;
P2 "Tag Schema Audit" in `BACKLOG.md`). MaskGCT `2409.00750` architecture corrected to `diffusion`;
its concept membership is a BACKLOG item for integration. **Next: pre-flight from
`interspeech-2026-2447`** (DiaMoE-TTS), then `-2481`, `-2584`, `-2658`, `-2730`, `-2749`, `-2764`, `-2784`
(19 ISCA-only records left on 2026-09-27, then 23 arXiv records on 2026-09-28 to 09-30). At IN-F5
`interspeech-2026-3366`, check whether arXiv 2505.20693 "Phir Hera Fairy" (same authors, retitled, not
in the corpus) is its preprint. Standing block `q3_base_1212.md` (infra 38f08da) plus the ISCA-only
block. EMNLP 2026 fetch still pending (`BACKLOG.md`). Site bumped to content `25b7711` at session
close (site `d6e4033`).

**2026-12-12: #190 and Q3-b53 to Q3-b58 done, 31 pages (#190-#220),** over 2026-12-07 and 2026-12-12;
Q3-b56 to Q3-b58 pre-flighted this session. Q3 2026: 319 ingested, 77 accepted (all parsed), 240
rejected. Q4 2026: 24 accepted. Corpus 1,374 pages. Queue resolved (24 items, 3 page changes, one
new BACKLOG item). Phonikud `interspeech-2026-0604` recorded as the Interspeech version of
`2506.12311` (duplicate, rejected). **Next: pre-flight from `interspeech-2026-0894`**, then
`-0919`, `-0930`, `-0942`, `-0998`, `-1069`, `-1086`, `-1224` (54 accepted records left on
2026-09-27, then 23 on 2026-09-28 to 09-30). Standing block `q3_base_1207.md` (infra d093adb) plus
the ISCA-only block (protocol section 4). EMNLP 2026 fetch still pending (`BACKLOG.md`). Site
bumped to content `c5a7160` at session close (site `79299b3`).

**2026-12-02: Q3 sweep batch Q3-b51 and #186-#189 of Q3-b52 done, 9 pages (#181-#189).** Stopped
at 83% weekly usage. Q3 2026: 288 ingested, 109 accepted (all parsed). Q4 2026: 24 accepted.
Corpus 1,343 pages. Queue resolved (4 items, 2 changes). **Next: #190 `2607.04195`** (noisy-environment
codec adaptation), then Q3-b53 to Q3-b55, already pre-flighted on 2026-12-01 (list under item 1).
**EMNLP 2026 (October 24-29) is published and was never fetched:** DuraS2ST `2609.33742` was
switched to `2026.emnlp-main.1525` and moved to Q4; at least 14 ingested Q3 pages and 4 Q2 pages
move to Q4 once the EMNLP task in `BACKLOG.md` runs (blocker for the Q2 manifest freeze). Standing
block `q3_base_1202.md` (infra 8dea354; EMNLP removed from the pending-acceptance list). Site bumped
to content `8f9e8db` at session close (site `d2290c6`).

**2026-12-01: Q3 sweep batches Q3-b46 to Q3-b50 done, 25 pages (#156-#180).** Pre-flighted and
ingested in one session (started 2026-11-30). Q3 2026: 279 ingested, 119 accepted (all parsed).
Corpus 1,334 pages. Queue resolved (12 items, 3 changes). All 25 were ISCA-switched Interspeech
2026 records (2026-09-27). **Next: pre-flight from `2606.23285`** (segmentation width and cluster
size for resynthesis, Interspeech 2026); the remaining 2026-09-27 records are mostly ISCA-switched
(same source-version block). Standing block rebuilt from the current protocol section 4
(`q3_base_1130b.md`, infra 209a501). Site bumped to content `5b776a9` at session close (site
`b528ab4`).

**2026-11-30: Q3 sweep batches Q3-b40 to Q3-b45 done, 30 pages (#126-#155),** the first 18
ISCA-version Interspeech 2026 pages (source-version block in `docs/ingest-protocol.md` section 4).
Known duplicate pairs met while linking (all already in the deferred `BACKLOG.md` duplicates item,
link the canonical one only): SALM-Duplex (`interspeech-2025-0874` / `2505.15670`), DualCodec
(`interspeech-2025-0468` / `2505.13000`), LLaMA-Omni 2 (`2025.acl-long.912` canonical /
`2505.02625`), MELLE (`2025.acl-long.65` / `2407.08551`, met 2026-12-01). Site bumped to content
`1dedbda` at session close (site `036e72a`).

**2026-11-29 (evening): Q3 sweep batches Q3-b36 to Q3-b39 done, 20 pages (#106-#125); pre-flight
of Q3-b40 to Q3-b45 (#126-#155, 30 papers) done the same night and ingested 2026-11-30 (above).**
When pre-flighting, also scan page 1 for workshop running headers (DCASE 2026 on `2609.25379` was
missed by the notice regex). Site bumped to content `91eae63` at session close (site `b4557a1`).

**2026-11-29 (later): citation-discovery catch-up complete, 40 of 40** (CD-7 to CD-9, 9 pages;
queue resolved). Next session: the Q3 sweep from `Q3-b36` (item 1 below); the CD items under item 0
are done. Site bumped to content `4a9bb79` at session close (site `d9a2b1b`).

**2026-11-29: Q2 quarter-close venue check done, no new pages.** 13 Q2 pages were re-dated into Q3
(5 ACL, 6 ICML, 2 ICPR; already ingested, so not part of the Q3 sweep queue), 14 gained venues within
Q2, 7 were recorded as not accepted; Q2 integration can regenerate its manifest. Everything below
from 2026-11-28 still holds.

**2026-11-28: citation-discovery sources completed, no pages.** All 40 records now have a
parsed source: VCTK and LJSpeech as Tier 2 stubs from their dataset pages, PESQ and STOI from public
PDFs, X-Codec switched to its AAAI proceedings PDF. Citation discovery: 31 of 40 ingested, 9 left,
all venue-checked and parsed (CD-7 rows 3-4, CD-8, CD-9 below); nothing waits on the user. Q3 sweep
unchanged since 2026-11-26: 192 ingested, 194 accepted (all parsed), 239 rejected; next batch
`Q3-b36`, next paper `#106`, from `2609.19334` (2026-09-18). Q4 2026: 23 accepted. Corpus 1,251
pages. Manual Verification Queue: no open items. To resume:

**Session order (user, 2026-11-22, repeated 2026-11-25 and 2026-11-26): pre-select several batches up front with
full pre-flight (four batches of 5), papers one at a time with cleanup and QC after each, batch
summary then go-ahead; the queue is taken at the session end, one item at a time.** Scope
rejections at pre-flight are refilled from the next candidates so each batch stays at 5.

0. **Ask the user at session start which stream this session runs** (user, 2026-11-22): the Q3
   sweep (item 1) or the citation-discovery catch-up (2025Q3–2026Q2 refresh, record
   `docs/records/2026-11-22-discovery-quarterly-top100-2025Q3-2026Q2.md`). Sessions are not mixed.
   **Citation-discovery cadence (user, 2026-11-24):** each batch holds a single tier; Tier 1 one
   paper at a time with cleanup and QC, Tier 2 stubs 5 in parallel via the lightweight agent (page
   only, Mitigation B) with cleanup run sequentially afterwards. Peer-reviewed versions are applied
   to these records before ingest (Option A, user 2026-11-24; protocol section 2). **Venue pass done
   2026-11-27** for all remaining parsed records (`raw/pipeline_log.md`). Remaining:
   - **CD-7 rows 3-4, Tier 1 (one at a time):** UTMOSv2 `2409.09305` (preprint, SLT 2024 note,
     `https://doi.org/10.1109/slt61566.2024.10832315`), X-Codec `2408.17175` (switched 2026-11-28:
     AAAI 2025 proceedings parse primary, `preprint/` context only; card `AAAI · 2025 ·
     Conference`, no italic note).
   - **CD-8, Tier 2 (5 stubs in parallel, page only):** CAM++ `2303.00332` (Interspeech 2023 ISCA
     parse), Stable Audio Open `2407.14358` (preprint, ICASSP 2025 note), Qwen3-ASR `2601.21337`
     (technical report), PESQ `icassp-2001-pesq` and STOI `icassp-2010-stoi` (ICASSP author-format
     PDFs; STOI carries `url_author_copy`, so its card gets `[→ Author copy]`).
   - **CD-9, Tier 2 (2 stubs):** VCTK `cstr-vctk-2019`, LJSpeech `keithito-ljspeech-2017`: source
     is the dataset page (`paper.md` source note); tell the agent there is no paper, no experiments
     and no metrics, the card links `url` (the dataset page), and Context describes the dataset.
   **Prompt practice (2026-11-27):** gather later-paper mentions in the main session (grep
   `papers/*.md` for the ID and name, read the lines) and pass the quoted lines into the prompt; the
   agent's permission check can deny reading other pages (SyncLLM). Standing block:
   `cd_prompt_base.md` pattern (protocol section 4 block, callout limit, quoted type table, tagging
   rules, citation-discovery context with the infra commit).
1. **Continue the sweep** with a pre-flight from `interspeech-2026-0894` (2026-09-27, ISCA-only
   records; batch Q3-b59, paper #221 onwards). For each ISCA-only record search arXiv for a twin by
   title (record it as `url_preprint` + `source_ids.arxiv`, card `[→ Preprint]`) and title-match the
   whole corpus for an earlier arXiv page (Phonikud precedent: a duplicate of an ingested page is
   recorded via a `docs/records/` peer-reviewed-version file, never re-ingested). Pre-flight each
   batch (duplicates against the whole corpus, scope, venue claims, page-1 notices and running
   headers with `pypdfium2`).
2. **Peer-reviewed versions** (rule: `docs/schemas/metadata.md`, "Source Version at Ingest"):
   - The 65 arXiv-canonical Interspeech 2026 records are switched to ISCA and re-parsed: when the
     sweep reaches 2026-09-27, tell the agent the ISCA parse is primary and `preprint/` is context
     only, and check figure-1 for the ISCA logo. `2606.11681` UR-BERT's camera-ready drops the arXiv
     appendix: point the agent at `preprint/` for those details.
   - EMNLP 2026 is published (ACL Anthology, October 24-29, 2026): verify there and apply the date
     rule, which moves the paper to Q4 (DuraS2ST `2609.33742`, 2026-12-01). SLT 2026, APSIPA ASC 2026
     and ISCSLP 2026 acceptances: ingest the preprint on its arXiv date (APSIPA/ISCSLP: user 2026-11-22, proceedings not yet indexed).
   - ICML camera-ready on arXiv (PMLR line): present as the ICML version; an IEEE accepted-manuscript
     notice does not count. Journal versions whose PDF is blocked for scripts: preprint plus
     `url_peer_reviewed`, `source_ids.doi` and the italic note.
3. **Q4 2026 records** (23, incl. COLM `2609.18677` re-dated 2026-11-26) follow the Q3 sweep in date order.
4. **New rules 2026-11-26** (in `docs/ingest-protocol.md`): batch labels `Q{quarter}-b{n}`
   counting across the quarter (section 3); a user-verified accepted-paper list re-dates an
   OpenReview-gated acceptance (COLM `2609.18677`); a non-archival workshop acceptance gets the
   closing sentence naming the workshop as non-archival (CVSS-X); an AAAI copyright line on page 1
   is the submission template, not an acceptance (`2609.14817`).
   Rules of 2026-11-25: render page 1 and check
   header logos before the "Independent Researcher" fallback (AuK); `spoken-language-model` covers
   existing speech LMs fed real audio and measured (do not write "adapted LLM only" in a prompt).
   Pending acceptances (EMNLP, SLT, ISCSLP, NCMMSC, AACL-IJCNLP Findings) get the closing Field
   Significance sentence on a preprint card (`2608.23791` precedent). One-off carve-out applied:
   `multilingual-tts` on the robustness evaluation `2609.11545` (False Resonance rule).

**Side threads (not blocking):** privacy/security vocabulary gap and duplicate page pairs in
`BACKLOG.md`; OpenReview live fetches are blocked (use `openreview.py --from-file`).

**Agent prompts:** extract the standing block from protocol section 4 to a scratch file once per
session (`awk` over section 4 from "- Run from") and paste it verbatim into every prompt, followed
by the callout limit, the quoted SKILL.md `field_significance.type` table, the tagging rules and
paper-specific notes. Agent runtimes on 2026-11-22: 2-6 min typical; 103-130 min outliers
(SimulS2ST-Omni, PACodec). A session-limit cutoff left nothing written (EntangleCodec): check the
worktree, then retry directly. Recurring catches: agents still tag `evaluation-metrics` for
unvalidated new metrics, and trim non-slug fields along with capped slugs.

**Cadence:** see `docs/ingest-protocol.md` section 3; follow whichever cadence the user most
recently requested (2026-11-22: four pre-selected batches of 5).

---

## Success Criteria

- All accepted Q3 2026 papers have `status: ingested` in `raw/metadata/`
- Health check passes corpus-wide with zero errors:
  ```bash
  .venv/bin/python scripts/health_check.py --module ingest --wiki-dir /Users/sribeiro/Documents/Coding/speech-generation-wiki/speech-generation-wiki-content-ingest
  ```

---

## Methodology

The procedure (cadence, per-paper cleanup and QC, tagging rules, claims format, interruption
recovery, commit workflow) is canonical in `docs/ingest-protocol.md` and the ingest `SKILL.md`.
This section keeps the scope precedents and gaps carried forward from the Q2 2026 sweep, plus
anything specific to Q3 2026.

### Corpus-scope precedent chain (when a paper's generative-speech connection is unclear)

The test is **subject-matter relevance to TTS/VC/SCA** (including data/tooling/methodology work
squarely in service of speech generation), not literally "does the paper train a model." Read the
actual paper before deciding — task tags and relevance scores are not reliable signals on their
own. See [[feedback_corpus_scope_asr_false_accept]] for the full precedent chain, summarized:

- **Reject** — FAMA, MLC-SLM challenge summary: pure ASR/speech-translation/diarization papers
  whose only connection to "generative" is surface-level terminology ("speech LLM") in the title.
- **Accept** — 2506.04077 (TTS-as-data-augmentation): TTS is not the primary contribution, but the
  paper genuinely and methodologically engages with a TTS system (real claims about its behavior).
- **Accept (scope exception)** — 2510.03111 (TTS preprocessing pipelines): no TTS model trained or
  evaluated, but the paper's entire subject matter IS TTS data curation — it's a different axis
  from FAMA/MLC-SLM entirely, not an exception to that rule.
- **Accept (precedent reapplied)** — AURA, then VoiceAgentBench (2510.07978): agentic tool-use
  benchmarks where TTS/VC is incidental to the voice interface and never evaluated as output.
  Accepted for consistency once the shape was already decided once — when a new paper matches an
  already-decided precedent this closely, surface the match explicitly rather than re-deciding
  the underlying scope question fresh each time.
- **Accept (one-off override, not a precedent)** — 2510.09424 (Spoken Dialog State Tracking):
  zero TTS/VC/synthesized-speech output, structurally a FAMA/MLC-SLM match, but the user overrode
  explicitly as a one-off. A second same-shape paper (2511.22503) was evaluated fresh afterward
  and rejected — do not treat this override as license to wave through future DST papers.
- **Accept (new precedent shape — analysis-of-existing-speech)** — 2512.16832 (prosody/text
  information-theoretic analysis): no TTS/VC/SCA system built or evaluated, purely a linguistics
  analysis paper, but accepted as directly useful background for prosody-control/expressive-TTS
  research. A genuinely new shape distinct from 2510.03111 (tooling-for-building-speech) — this is
  analysis-of-existing-speech instead. Extended once more by 2512.21706 (full-duplex
  conversational-behavior-reasoning), which is closer to this shape than a genuine generation
  paper despite constructing a real audio training corpus and benchmarking real speech-generation
  systems. Each of these is judged and accepted fresh as its own case, not auto-approved — see
  [[future_dst_scope_expansion]] for the standing P2 backlog item to eventually widen the
  controlled vocabulary so these stop needing one-off calls.
- **Narrow accept (tri-domain audio, genuine speech-reconstruction evidence)** — DashengTokenizer
  (2602.23765): a tri-domain (speech/music/sound) audio tokenizer with no TTS/VC generation
  component, but accepted on `task: [codec]` alone because it reports a genuine SEED-TTS
  speech-reconstruction benchmark against known in-corpus TTS codecs. Distinct from the plain
  reject shape of tri-domain papers with zero speech-specific evaluation (SemanticVocoder,
  TQCodec). See [[feedback_corpus_scope_nonspeech_audio_and_zero_metric]].
- **Framing-plus-infrastructure accept (zero-metric, not a blanket rule)** — VietNormalizer
  (2603.04145): explicitly TTS-pipeline-framed but reports zero quantitative results of any kind.
  Accepted on the strength of genuine open-source infrastructure value, judged case-by-case — this
  is a materially weaker empirical case than the 2510.03111 precedent it invoked, so do not treat it
  as license to accept every zero-metric TTS-adjacent tooling paper.
- **Reject (curiosity papers, user 2026-11-01)** — Interspeech 2026 review: papers worth reading
  but not about generating or evaluating synthetic speech are out. Rejected: perception or
  behaviour studies where a TTS or voice-assistant voice is only a stimulus (voice-cloned emotion
  recognition, phonetic alignment to Siri), speech-LM safety interpretability with no generation
  (consistent with SPIRIT), dialogue interaction-quality modelling from user-side features (left
  to [[future_dst_scope_expansion]]), mechanical vocal-tract synthesis with no metrics, codec
  benchmarks on non-speech health signals, and S2S tutoring demos with TTS as a black box.
  Accepted: listener studies that evaluate TTS output itself with real raters (racial identity in
  TTS voices; robot TTS prosody with a fine-tuned Matcha-TTS and 160 raters), and watermarking
  built into TTS sampling. See [[feedback_corpus_scope_curiosity_papers]].
- **Review-queue decisions, 2026-11-07** (arXiv top-up; full reasons in `raw/review_queue.md`):
  - *Prosody analysis with no system:* the curiosity rule wins over the one-off `2512.16832`
    accept (`2608.30260` syntax-prosody rejected); an analysis framed entirely as design input
    for a generation task is accepted (`2608.27848`, cross-lingual prosody for expressive S2ST).
  - *Brain-signal input:* no standing rule, decide each paper by hand (user). Accepted
    `2609.04455` Brain2Speech-Net (TTS latent-space backbone, the MiSTR shape; `TTS` fallback tag,
    flag at ingest); rejected `2609.37601` SENSE (non-invasive EEG neuroscience, MindVoice shape).
  - *Anti-cloning and detection:* imperceptible protection evaluated against VC/TTS models is
    accepted (Mimic Blocker, NaVo, `2610.00662`); so is work that modifies and evaluates a TTS
    system to study detection evidence (`2609.30983`). Pure detectors, attribution and forensics
    stay rejected.
  - *Full-duplex speech LMs:* memory (`2608.26005`), adversarial robustness with a trained
    defence (`2609.27378`) and an S2S gender-bias audit of the rendered voice (`2609.09263`)
    accepted. `2609.15759` (ASR head in a duplex S2S model) was accepted over a recommended reject
    and is not a precedent: plain ASR-with-speech-LM-framing papers stay rejected (TS-OPD
    `2609.29464`).
  - *Turn-taking detection benchmarks* are accepted (`2608.25218` TurnBench), following Easy Turn
    and DualTurn.

### Interspeech 2026 duplicates and peer-reviewed versions

The ISCA fetch (2026-11-01) marked every proceedings record that duplicates an existing record as
`is_duplicate` with the existing record canonical, and copied the ISCA key and DOI into the
canonical record's `source_ids`. So for the 65 accepted re-dated arXiv records that are
Interspeech papers, ingest the arXiv record (its PDF and parse) as usual. 56 of them have
`source_ids.isca`; the other 9 matched ISCA entries the keyword filter dropped, so look their key up
on the ISCA index when the link is needed. The ISCA URL for the peer-reviewed link is
`https://www.isca-archive.org/interspeech_2026/{source_ids.isca}.html`. The reverse case (from the
2026-11-07 top-up): 13 ISCA records have an arXiv preprint marked as their duplicate, with the
ISCA record canonical; ingest those from the ISCA PDF, and the arXiv ID is in `source_ids.arxiv`. Before writing any Q3 page,
check whether the peer-reviewed-version rule (`BACKLOG.md`) has landed: if it has, the page needs
the `url_peer_reviewed` link and note from the start.

### arXiv full-version / extended-paper dedup

Some papers get a later arXiv "full version" under a completely different, unrelated-looking ID
(e.g. `2501.15907` was the full version of the already-ingested `2407.05361` Emilia paper). Check
`arxiv_comment` for "full version of X" / "extended version" / "journal version" language whenever
a candidate's arXiv ID prefix doesn't match its `published_date` — this is a stronger and cheaper
signal than assuming it's just the routine chronological-ordering gotcha below. If found and the
referenced ID is already ingested, surface it to the user rather than deciding unilaterally; the
resolution isn't always the same (compare to the plain French/English duplicate case, which was a
straightforward reject-the-non-canonical-version). See [[feedback_arxiv_full_version_dedup]] for
the full resolution procedure (keep canonical ID, re-ingest its content from the fuller paper,
backfill `source_ids`, add an editorial note on the page, log as `misc` not `ingest`).

Also check the INGEST_RESULT signal for `review_flags`; if present, add the paper to the
**Manual Verification Queue** below and resolve by hand after the batch — don't block the next
paper on it (see [[project_review_flags]] for the precision-gate rule agents apply before
flagging). Note: agents sometimes omit the `INGEST_RESULT` signal entirely, especially on a retry
after an interruption — this is not itself an error, just verify the files directly. Also don't
trust an agent's closing summary in general — it sometimes narrates a correct decision while the
actual file contradicts it; always re-read the real file (see [[feedback_agent_selfreport_unreliable]]).

### arXiv ID prefix vs. published date

Some papers carry a misleading arXiv ID prefix (e.g. a `2604.xxxxx` ID for a paper actually
published in March). Always trust `published_date` in `raw/metadata/{id}.json` for chronological
ordering and quarter assignment, not the ID prefix. This recurred repeatedly across Q1 2026 (e.g.
`2604.03279`, `2604.01247`, `2604.08558`, `2604.08562` were all genuinely Q1 papers despite the
`2604` prefix) — expect the same in Q3 2026, where most Interspeech 2026 papers carry `2601`-`2606` arXiv prefixes but a
`2026-09-27` `published_date` and sort by date every time, never by ID prefix.

### Known open vocabulary gap

No canonical vocabulary term currently covers non-text-input speech generation (brain-signal
decoding, lip-to-speech, audio-continuation-only systems). The gap applies only when there is no
text input: text-driven TTS with visual or other non-text conditioning (e.g. sign-video prosody in
`2604.10413`, video prosody in `interspeech-2025-1494`, face-based voices) is plain `TTS`, not a
fallback. A possible `V2S`-style task term is a deferred `BACKLOG.md` item (2026-10-17). Several Q3/Q4/Q1 2026 papers were tagged
`TTS` as the closest fit pending a user decision on whether to add a dedicated term (e.g.
`2602.11477`, lip-to-speech, applied the standing fallback explicitly in Q1 2026). If this recurs in
Q3 2026, tag `TTS` as the same fallback and flag it in the Manual Verification Queue rather than
inventing a new term unilaterally.

---

## Session Log

### Session 2026-12-16 (later): CD-10 and CD-11, 2026Q3 citation-discovery papers

| # | ID | Paper | Venue (source) | Tier | Level | Concepts |
|---|---|---|---|---|---|---|
| 1 | 2005.11129 | Glow-TTS | NeurIPS 2020 (proceedings PDF) | 1 | foundational | transformer-enc-dec-tts, subjective-evaluation |
| 2 | 2305.18975 | kNN-VC | Interspeech 2023 (ISCA PDF) | 1 | high | voice-conversion, self-supervised-speech, gan-vocoder, subjective-evaluation |
| 3 | 2306.07691 | StyleTTS 2 | NeurIPS 2023 (proceedings PDF) | 1 | high | diffusion-tts, gan-vocoder, self-supervised-speech, zero-shot-tts, subjective-evaluation |
| 4 | 2305.13516 | MMS | JMLR 2024 (JMLR PDF) | 1 | high | multilingual-tts, gan-vocoder, self-supervised-speech, subjective-evaluation |
| 5 | 2301.13662 | InstructTTS | IEEE TASLP (arXiv text, venue link) | 1 | high | instruction-conditioned-tts, diffusion-tts, emotion-synthesis, disentanglement, neural-codec, subjective-evaluation |
| 6 | 2105.01051 | SUPERB | Interspeech 2021 (ISCA PDF) | 2 | high | self-supervised-speech |
| 7 | 2110.01763 | DNSMOS P.835 | ICASSP 2022 (arXiv text, venue link) | 2 | moderate | evaluation-metrics |

Per paper: foreground agent (stubs in parallel, page only), `cleanup.py`, `qc.py`, a number check of every
decimal against the PDFs (only IDs, DOIs and figures quoted from other corpus pages were missing), and a
read of the page. Verified on the page as stated in the source: MMS Table 9 vs Table 8 MOS mismatch;
InstructTTS AXY test described as style relevance (§VI-B, Table III) and as prosody naturalness (§VII-A).
Queue (user): see Resume Here. Corpus-wide ingest health check PASS (0 errors, 1,158 baseline warnings).

### Session 2026-12-16: Q3 quarter-close venue check

Candidates: `audit_peer_reviewed_versions.py` (140 unfrozen Q3), an `arxiv_comment` venue scan (67)
and ISCA duplicates pointing at arXiv-venue pages (28), unioned to 177; none is in a claim YAML.
About 140 needed nothing (96 venue-dated, 28 Interspeech arXiv twins already dated 2026-09-27,
Phonetica and SPECOM dated, about 30 "submitted to" or under review, CVSS-X non-archival, NCMMSC 2025
user exception). The whole quarter was also matched against the 2026.emnlp, 2026.findings and
2026.aacl Anthology XML by title words and author surnames, which found 5 EMNLP pages with no
acceptance comment. Crossref verified ICME and IWAENC; SLT, NCMMSC, ISCSLP and APSIPA 2026 had no
deposits and the SLT site did not resolve. User decision: keep those 19 as accepted-unverified in Q3
and do not hold the quarter (the wiki tracks the field as papers appear; venues follow in a yearly
sweep). Health check ingest PASS (0 errors); 1,450 pages.

Citation-discovery refresh (section 10 step 1): `citation_index.py` rebuilt; `citation_quarterly_top.py
--quarters 2026Q3` over 381 citing papers gave 7 not in the corpus out of the top 100 (93 already in).
The user approved all 7 with the suggested tiers; MMS is Tier 1 / `tts-vc` for its 1,100-language TTS.
`citation_discovery_fetch.py` was generalized (quarters from the manifest header, `--tier`, `--role`).

### Session 2026-11-01: bootstrap

Created from the Q2 doc after the Q2 sweep closed. The same day's Interspeech 2026 ISCA fetch
(fetcher fixes, 203 records, 109 duplicates, 70 new accepted, two Q2 pages re-dated, PDFs
downloaded) is logged in the archived Q2 doc's Session Log and in `raw/pipeline_log.md`.

### Session 2026-11-07: arXiv top-up, downloads, parse batches 1-3

- **Fetch.** `arxiv.py --date-from 2026-08-20 --date-to 2026-09-30` (cs.SD+eess.AS, 144 written)
  and `arxiv_oai.py --set cs.CL` for the same window (29 written, 53 already in the corpus).
- **Dedup.** Title, author and abstract match of the 173 against the whole corpus: 13 are arXiv
  preprints of Interspeech 2026 ISCA records. Neither version ingested, so the existing ISCA
  record stays canonical (now written into `docs/schemas/metadata.md`); the ISCA records gained
  `source_ids.arxiv` and the arXiv dates (the metadata check requires `preprint_date` and
  `version_date` on any record with an arXiv ID). Kept as separate works: `2609.34052` (extends
  ingested `2603.18359`) and `2609.15184` Cross-Lingual F5-TTS 2.
- **Filter** (filter agent): 160 scored, 110 accepted, 11 review, 39 rejected (14 pure
  deepfake-detection papers rejected per the corpus precedent). User decided the 11 in five
  themed batches: 9 accepted, 2 rejected (see the Methodology precedent list).
- **Downloads.** 224 arXiv PDFs, 0 failures. Re-pinning to the downloaded version changed 37
  `published_date`s: 13 papers moved to Q4 (October/November revisions), and `2608.26146` moved
  to Q2 (arXiv's only version is dated 28 Jun 2026 despite the 2608 ID). Expect this on any
  download run: the version date of what is downloaded is canonical.
- **Parse** batches 1-3 (120 papers, July 1 to September 11), 0 failures. Batch 2 hit the 2 h
  background limit at 38/40 (finished in a second run); batch 3 ran as two runs of 20. LILAC
  `2608.05727` had an empty `references.json` (headless AAAI bibliography after an AI-disclosure
  and an Acknowledgements heading, which stop the after-Conclusion fallback); rebuilt by hand from
  `paper.md` with the converter's `_parse_ref_string` (36 refs). The user declined an extractor
  fix for now.
- Commits: `ac1427c` (fetch, filter, review), `6c4fe03` (downloads), plus the wrap-up commit.

### Session 2026-11-08: parse batches 4-5

- **Batch 4** (40 papers, published 2026-09-11 to 09-24): 40 done, 0 failed, two runs of 20
  (78 min), 0 flagged by the post-parse check.
- **Batch 5** (40 papers, published 2026-09-24 to 09-27, including the first 13 ISCA PDFs): 40 done,
  0 failed, two runs of 20 (48 min), 0 flagged.
- Citation index rebuilt after each batch (now 25,248 entries, 1,392 corpus papers). The
  content-ingest worktree was fast-forwarded to content `main`. The sibling peer-reviewed-version
  stream landed on `main` during the session and was merged into `work/ingest` at wrap-up; no ingest
  pages were written.

### Session 2026-11-11: parse batches 6-7, peer-reviewed-version check

- **Batch 6** (40 ISCA PDFs, 2026-09-27): 40 done, 0 failed, two runs of 20 (49 min), 0 flagged.
- **Batch 7** (17 ISCA + 23 arXiv to 2026-09-30, plus Q2 `2608.26146`): 41 done, 0 failed (68 min).
  `interspeech-2026-kato26_interspeech` and `-pine26_interspeech` are under 100 lines: 2-page
  Show & Tell demos, all sections present, reference counts match the highest in-text citation.
  **All 364 accepted Q3 records are parsed.** Citation index: 25,900 entries, 1,473 corpus papers.
- **Peer-reviewed-version check** (read-only `audit_peer_reviewed_versions.py` against
  content-ingest). The Q1 batch is released (content `844fb57`, infra `8e25555`, both in the ingest
  worktrees); no other venue batch has run. Q3-relevant findings:
  - 50 accepted Interspeech 2026 records carry `conference_date` and ISCA source IDs; they only lack
    `url_peer_reviewed`/peer-reviewed venue (the open Interspeech batch).
  - 9 accepted records were dated 2026-09-27 with no ISCA source ID (6 from the arXiv comment;
    `2606.18072`, `2606.23285`, `2607.14310` found later the same day by querying metadata
    directly, which the audit had grouped differently). Their titles failed the ISCA fetch's keyword
    filter, so no ISCA record existed to match. **Verified 2026-11-11 against the ISCA archive index
    and paper pages**; all stay Q3, no date change. Inputs for `use_peer_reviewed.py` (landing page
    `https://www.isca-archive.org/interspeech_2026/{slug}.html`, PDF `{slug}.pdf`):

    | arXiv ID | ISCA slug | DOI | Match |
    |---|---|---|---|
    | `2606.10591` | `liang26d_interspeech` | 10.21437/Interspeech.2026-3355 | exact title, 4/4 authors |
    | `2606.19951` | `takagi26_interspeech` | 10.21437/Interspeech.2026-1478 | exact title, 4/4 authors |
    | `2606.22009` | `koriyama26_interspeech` | 10.21437/Interspeech.2026-1800 | exact title, 1/1 author |
    | `2606.31365` | `grundhuber26_interspeech` | 10.21437/Interspeech.2026-2406 | exact title, 2/2 authors |
    | `2607.19033` | `wagner26b_interspeech` | 10.21437/Interspeech.2026-2817 | exact title, abstract similarity 0.98; ISCA camera-ready PDF lists only Laurin Wagner, arXiv lists four authors; same work |
    | `2607.22658` | `wang26fa_interspeech` | 10.21437/Interspeech.2026-2938 | exact title; ISCA adds Najim Dehak and Laureano Moro-Velázquez to the 6 arXiv authors |
    | `2606.18072` | `dai26c_interspeech` | 10.21437/Interspeech.2026-791 | exact title, 8/8 authors |
    | `2606.23285` | `kando26_interspeech` | 10.21437/Interspeech.2026-999 | exact title, 4/4 authors |
    | `2607.14310` | `shigabeev26_interspeech` | 10.21437/Interspeech.2026-809 | exact title, 2/2 authors |

  - Acceptance-comment-only Q3 records: EMNLP 2026 (8, incl. non-archival SALMA workshop
    `2609.13413`), SLT 2026 (8), ICML 2026 `2607.09134`, ICME 2026 `2608.03021`, ASRU 2025
    `2607.19859` (would move to Q4 2025 if verified).
  - Would move into Q3 once verified: held `2606.12940` (ICML) and `2606.13006` (IJCAI); ingested
    Q2 pages `2603.17837`, `2604.12928`, `2605.27772`, `2606.01479` (ICML) and `2604.09111`,
    `2604.10413` (ICPR); ACL 2026 pages `2601.04029`, `2603.14432`, `2603.14889` depending on the
    ACL 2026 date; `2605.16026` is a TASLP extension of an ACL Findings paper (full-version check,
    not a re-date).
- **User decisions:** EMNLP and SLT 2026 records stay in Q3 on their arXiv dates and are swept
  now (2026-11-11). ~~The peer-reviewed-version batches run after the Q3 sweep~~ (superseded the
  same day by the next decision).
- **Source version at ingest (user decision 2026-11-11):** when a verified peer-reviewed version is
  known, the page summarizes it, with the preprint as context only and logged as `url_preprint`;
  otherwise the preprint is ingested; pages already written from a preprint get the link and note
  only, no re-ingest. Implemented the same day: `docs/schemas/metadata.md` ("Source Version at
  Ingest", new fields `url_preprint` and `pdf_path_preprint`, parse layout
  `raw/parsed/{id}/preprint/`), `docs/ingest-protocol.md` section 2, the ingest, lightweight-ingest
  and review skills, the metadata health check, and `scripts/ingest/use_peer_reviewed.py` (with
  `tests/test_use_peer_reviewed.py`; 57 tests pass, agents check passes). Dry runs on `2608.00011`
  and `2606.10591` matched expectations; nothing applied yet.
- **ASRU 2025 `2607.19859` StellarTTS:** verified via Crossref (DOI
  10.1109/asru65441.2025.11434642, ASRU 2025 proceedings, conference start 2025-12-06, 9/9
  authors). First posted to arXiv 2026-07-22, months after the conference, so it arrived with the
  Q3 arXiv fetch, but its canonical quarter is Q4 2025. **User decision:** it belongs to Q4 2025
  and is **excluded from the Q3 sweep** (363 remain). Re-date it through the peer-reviewed-version
  batch, then ingest it as a Q4 2025 page; the catch-up Q4 integration for it and `2506.04518` is a
  `BACKLOG.md` item.

### Session 2026-11-11: Q3 sweep batch 1

Numbered list confirmed by the user; actual IDs match #1-#4. All four are ACL Anthology workshop
records (proceedings-canonical, no known arXiv twin, so no `url_preprint`). One paper at a time,
cleanup and QC after each.

| # | ID | Result | QC catches and fixes |
|---|---|---|---|
| 1 | `2026.americasnlp-6.1` Myaamia TTS | low; `transformer-enc-dec-tts`, `gan-vocoder`, `subjective-evaluation` | Clean. Agent restored ± signs Docling dropped from Table 3 (Duration RMSE). Index count line 19 missed by `cleanup.py` (fixed by hand). |
| 2 | `2026.dravidianlangtech-1.3` Dravidian S2ST | low; `speech-to-speech` | **Architecture `transformer-enc-dec` removed** (vocabulary term is FastSpeech-family NAR; the paper's Whisper/IndicTrans2/SeamlessM4T are AR ASR/MT and nothing on the synthesis side is trained; 52 S2S pages use `[]`). Agent rebuilt garbled Table 1 cells from the PDF; cascade-beats-E2E in every cell verified against both tables. Same count miss, fixed by hand. |
| 3 | `2026.iwslt-1.11` HW-TSC cloning | low; `autoregressive-codec-tts` | Task VC dropped on the page (prompt-based TTS cloning, no source speech converted); metadata `task` left as the filter's value (239 pages already differ, the page is authoritative). Text-vs-table note (§4.2 names the wrong lowest Chinese similarity) verified against Table 1. |
| 4 | `2026.iwslt-1.12` four-system cloning benchmark | low; `related_concepts: []` | Garbled Table 1 rebuilt from the PDF text, verified row by row. Figure 2/3 vs Table 1 disagreements in the `[!warning]` verified visually (MOSS-TTS ja, Qwen3-TTS de, CosyVoice3 ja; Qwen3-TTS mean 0.10 vs 0.16). Review flag queued. |

- **New recurring issue, fixed:** `scripts/ingest/cleanup.py` did not update the homepage's
  `> N paper summaries` line (introduced by content commit `416ccd6`); a third pattern was added
  and verified on #3 and #4.
- **Prompt practice:** agents run from the session's own worktree, so the standing prompt now
  names the infra-ingest worktree as the working directory; the session worktree was fast-forwarded
  to `main` first so the preloaded skill is current.
- Corpus at **1,065** pages. Q3: 38 ingested, 360 accepted remaining (359 in the sweep), 229
  rejected.

### Session 2026-11-11: Q3 sweep batch 2

Actual IDs match #5-#8. First use of `use_peer_reviewed.py`: #5-#7 were arXiv-canonical records
with verified ACL Anthology versions (title, authors, DOI, July 2026), switched with `--apply`
(ACL PDF downloaded, arXiv parse moved to `preprint/`, metadata `url`/`url_preprint` updated) and
re-parsed (3 done, 0 failed, 39 s). Their pages link `[→ Paper]` (ACL) and `[→ Preprint]` (arXiv).

| # | ID | Result | QC catches and fixes |
|---|---|---|---|
| 5 | `2604.26136` OmniVoice LoRA cloning (IWSLT) | low; `diffusion-tts` | **The switch mattered:** the camera-ready Table 3 changed the fine-tuning results (French SIM 0.748 → 0.760, Chinese 0.719 → 0.732, Arabic CER 0.071 → 0.060) while §5.1 prose still quotes the preprint numbers; the page uses the proceedings table and says so (verified against both PDFs). VC dropped. Architecture `[diffusion, hybrid]` → `[diffusion]` to match the OmniVoice page's frontmatter (its index row says `diffusion, hybrid`). |
| 6 | `2606.07240` KIT GRPO cloning (IWSLT) | low; `autoregressive-codec-tts`, `multilingual-tts`, `rlhf-speech` | Proceedings and preprint text identical. List fields written in quoted form (`["TTS"]`), unquoted by hand. Table 1 and the Table 2 average misprint (91.64 vs 91.93) verified. |
| 7 | `2606.27380` presentation-coaching survey (BEA) | low; `related_concepts: []` | Accepted in triage. Survey format correct. CosyVoice 2 mis-grouped as non-autoregressive in §2, verified; noted as a factual correction. Review flag queued. |
| 8 | `2607.00946` emotion steering geometry (arXiv) | low; `emotion-synthesis`, `autoregressive-codec-tts`, `flow-matching` | Follow-up to CoCoEmo `2602.03420` by the same authors (separate work, cross-linked). Prior-publication notice (ICML 2026 workshop) found at pre-flight; kept arXiv, flag queued. Docling shifted Table 2 one column; rebuilt table verified against the PDF row by row. |

- Corpus at **1,069** pages. Q3: 42 ingested, 356 accepted remaining (355 in the sweep), 229
  rejected.

### Session 2026-11-12: Q3 sweep batch 3

Pre-selected #9-#24 (four batches, all ACL 2026 on 2026-07-02, ID order) with the full pre-flight;
the user confirmed the list. Actual IDs match #9-#12.

- **Pre-flight finding, later-version duplicate:** `2026.acl-long.863` DisCo_Speech is the ACL
  version of ingested `2512.13251` (exact title, same authors), which is in 6 claim YAMLs (frozen).
  User decision: ACL record -> `is_duplicate`, `canonical_id` 2512.13251, rejected; the page gains
  the ACL link and italic note, date and venue unchanged (`migrate_peer_reviewed_versions.py`,
  overrides `docs/records/2026-11-12-disco-speech-peer-reviewed-version.yaml`). The script appends
  its log lines to the end of both logs; moved by hand into the 2026-11-12 sections.
- **Preprint links:** arXiv twins found by API title+author search and set as `url_preprint` for
  #9 (2604.14920), #11 (2506.11160), #12 (2604.14932), #15 F-Actor (2601.11329, existing duplicate
  record), #16 VoiceStar (2505.19462), #17 Self-EmoQ (2606.09837); none found for #10, #13, #14,
  #18. #19-#24 are arXiv-canonical with ACL IDs and need `use_peer_reviewed.py` with explicit ACL
  URLs (no ACL duplicate record exists; all six ACL pages verified, exact titles, PDFs present).

| # | ID | Result | QC catches and fixes |
|---|---|---|---|
| 9 | `2026.acl-long.6` Dual-Axis Generative Reward Model | moderate; `spoken-language-model`, `evaluation-metrics` | Clean. `training: RLHF` for GRPO on the judge with a rule-based reward, matching WavReward. Agent omitted `rlhf-speech` (reward never used to train a dialogue model, §Limitations), but WavReward and SDiaReward both carry it: queued. Table 1/2 numbers verified. |
| 10 | `2026.acl-long.998` Rectifying the Emotional Flow | moderate (`architectural-novelty`, an inference procedure); `flow-matching`, `emotion-synthesis`, `subjective-evaluation` | Training-free sampler on frozen CosyVoice2/IndexTTS2/F5-TTS, page says frozen. Docling garbled Tables 2, 4, 5 (Expresso row lost), resolved by agent from the PDF; spot-checked Tables 2, 6, 7 against pypdfium2 text. Regressions reported (SMOS, recall, ES). Figure checked. Agent run took 61 min. |
| 11 | `2026.findings-acl.1004` S2ST-Omni | moderate; `speech-to-speech`, `spoken-language-model` | Cascade S2ST with off-the-shelf IndexTTS2 backend; no TTS slugs, no `multilingual-tts` (English output). No evaluated S2ST baseline has a page (verified against the index). VoxCPM1.5 backend linked to the VoxCPM page with the version stated. Figure checked. |
| 12 | `2026.findings-acl.114` WavAlign | moderate; `rlhf-speech`, `spoken-language-model`, `speech-to-speech`, `subjective-evaluation`, `evaluation-metrics` | `evaluation-metrics` from the judge-vs-human agreement study (Tables 5-6). Human-eval item count 80 (Table 4 caption) vs 40 (Appendix G.1, same SBS test): verified, stated neutrally on the page. Losses on BBH/IFEval/AdvBench reported. Figure checked. Agent run took 73 min. |

- Corpus at **1,073** pages. Q3: 46 ingested, 351 accepted remaining (350 in the sweep), 230
  rejected (+1 DisCo_Speech duplicate).

### Session 2026-11-12: Q3 sweep batch 4

`2026.acl-long.6` queue item resolved first (option A, `rlhf-speech` added). Preprint links set
for F-Actor and VoiceStar. Actual IDs match #13-#16.

| # | ID | Result | QC catches and fixes |
|---|---|---|---|
| 13 | `2026.findings-acl.1622` FlowTokenizer (REPA-H codec DiT) | moderate; `neural-codec`, `flow-matching`, `self-supervised-speech`, `gan-vocoder`, `autoregressive-codec-tts`, `subjective-evaluation` (6, at cap) | Page `task: [codec, TTS]` vs metadata `[codec]`: kept, since §3.6/Table 5 trains and evaluates the paper's own codec-token TTS with a new auxiliary loss (index row reads page frontmatter; metadata `task` left as filtered). SSL: MMS (wav2vec 2.0) is the alignment target. `gan-vocoder`: adversarial fine-tuning ablated (Table 3). Docling merged Table 3 UTMOS cells, resolved from the PDF. "Highest UTMOS among 24 kHz systems" checked (ties the single GT row, which is not a system). |
| 14 | `2026.findings-acl.199` Dual-Reasoner | moderate (`architectural-novelty`, `dataset-contribution`); `spoken-language-model`, `speech-to-speech`, `streaming-tts`, `rlhf-speech` | Agent rewrote the Field Significance opening as `**Moderate.**` to avoid an em dash; restored the template `Moderate — `. Five source discrepancies on the page all verified in the parse (MMAR S-M-S cells Table 2 vs 7; "w/o ACR" group described as with-ACR yet 51.88 vs 53.92; VoiceAssistant-400K Fast in text vs Slow in Table 6; "5.17" vs table 6.17; "2.25x over Think" is the Base ratio). Table 3 row recovered from the PDF. Figure checked. |
| 15 | `2026.findings-acl.242` F-Actor | moderate (`engineering-integration`); `spoken-language-model`, `speech-to-speech` | Clean. Human raters judged transcripts, not audio: no `subjective-evaluation`. Closed set of 52 speakers: no `zero-shot-tts`. SALMONN-omni left unlinked (paper cites the 2024 codec-free preprint, the NeurIPS page is a later retitled paper). Table 4 recovered from the PDF. |
| 16 | `2026.findings-acl.570` VoiceStar | moderate; `autoregressive-codec-tts`, `zero-shot-tts`, `transformer-enc-dec-tts`, `prosody-control`, `subjective-evaluation` | Wiki Connections MaskGCT bullet over-broad ("strongest long-form speaker similarity"; false at 40-50 s, where it is lowest on SpkSim); agent named it but did not fix it, reworded to 20-40 s. `transformer-enc-dec-tts` without the `transformer-enc-dec` architecture tag follows T5Gemma-TTS `2604.01760` (encoder-decoder AR codec LM). Short-form losses on Seed-TTS reported. Figures checked. Review flag: significance moderate vs high (queued). |

- Corpus at **1,077** pages. Q3: 50 ingested, 347 accepted remaining (346 in the sweep), 230
  rejected.

### Session 2026-11-12: Q3 sweep batch 5

VoiceStar queue item resolved first (keep moderate). Preprint link set for Self-EmoQ. #19 and #20
switched to their ACL versions with `use_peer_reviewed.py` (explicit `--url/--pdf-url/--venue ACL
--date 2026-07-02 --source acl=... --source doi=10.18653/v1/...`, no trailing slash, matching batch 2),
re-parsed (2 done, 0 failed, 2.1 min); ACL notice confirmed on page 1 of both PDFs. Actual IDs match
#17-#20.

| # | ID | Result | QC catches and fixes |
|---|---|---|---|
| 17 | `2026.findings-acl.740` Self-EmoQ | low (`engineering-integration`); `emotion-synthesis` | Agent tagged `subjective-evaluation` for 10 raters scoring text responses; dropped for consistency with F-Actor (#15, raters judged transcripts) and the protocol (humans must judge system output speech). Four source inconsistencies on the page verified in the PDF text (Table 3 vs 6 full-model row, FSM Effectiveness p < 0.01 with a higher mean, §4.4 overclaim vs Table 4, Table 11 row labels). Docling garbled Tables 3, 4, 6, 7, 11; resolved from the PDF. `emotion-synthesis` queued (emotion of the speech is never measured). |
| 18 | `2026.findings-acl.940` Beyond Sentence-level Labels (Emotional-Context-TTS) | moderate (`dataset-contribution`, `engineering-integration`); `emotion-synthesis`, `instruction-conditioned-tts`, `autoregressive-codec-tts`, `subjective-evaluation` | Fine-tuned CosyVoice 2: `autoregressive-codec-tts` and `[autoregressive-LM, flow-matching, hybrid]` follow the CosyVoice 2 page and CoCoEmo; frozen flow decoder gets no `flow-matching` slug. Warning callout stated the agent's inference (test descriptions derived from target audio) as fact; hedged to what the paper says. |
| 19 | `2503.05085` S2S-Arena (switched to ACL `2026.acl-long.1615`) | moderate; `spoken-language-model`, `speech-to-speech`, `subjective-evaluation`, `evaluation-metrics` | Tags follow VoiceBench `2410.17196` (benchmark measuring generated speech of S2S models, judge validated against humans, Table 3). Text-vs-table mismatches (most wins 140 vs Kimi-Audio 142; Doubao cited as flow-matching evidence with unknown architecture) verified in the PDF; page reports the table values. Docling parse lacks Table 4 values; checked via pypdfium2. |
| 20 | `2503.23439` Speculative End-Turn Detector (switched to ACL `2026.acl-long.2094`) | moderate (`dataset-contribution`, `engineering-integration`); `self-supervised-speech` | In scope by precedent (Phoenix-VAD `2509.20410`; turn-taking benchmark accept 2026-11-07). Fine-tuned wav2vec 2.0 earns `self-supervised-speech`; no LLM consumes speech, so no `spoken-language-model`. GRU size (202K vs 1M) and TTS voice count (2 vs 3) inconsistencies verified in the PDF text. Agent fixed its own over-narrow F1-drop range before finishing. |

- Corpus at **1,081** pages. Q3: 54 ingested, 343 accepted remaining (342 in the sweep), 230
  rejected.

### Session 2026-11-12: Q3 sweep batch 6

Self-EmoQ queue item resolved first (keep `emotion-synthesis`). #21-#24 switched to their ACL
versions with `use_peer_reviewed.py` (explicit ACL URLs as in batch 5) and re-parsed (4 done, 0
failed, 6.5 min); ACL notice confirmed on page 1 of all four PDFs. Actual IDs: #21, #23, #24
ingested; **#22 `2604.06871` held at the scope check, not ingested** (switched and parsed only).

| # | ID | Result | QC catches and fixes |
|---|---|---|---|
| 21 | `2505.22765` StressTest (ACL Findings `2026.findings-acl.64`) | moderate (`evaluation-contribution`, `dataset-contribution`, `empirical-benchmark`); `spoken-language-model` | No `prosody-control`: stress in the synthetic training data comes from an API markup trick checked only as a data filter. Paper error verified in the parse: §5.4 credits StresSLM with SSD 88.3/83.5, which are WhiStress's F1 in Table 3. LLaMA-Omni linked as `2409.06666` (legacy dedup pointer target). Table 10 recovered from the PDF. |
| 22 | `2604.06871` Affinity Pooling (speech-LM token redundancy) | **held: scope** | Input-side token merging for Qwen2-Audio and Kimi-Audio, evaluated only on ASR, spoken QA and speech translation (text output). Matches the FastLongSpeech reject (2026-07-27, input compression for Qwen2-Audio, understanding-only) and the FAMA/MLC-SLM rule. Pending user decision. |
| 23 | `2604.11096` CSLM (ACL Findings `2026.findings-acl.642`) | moderate (`engineering-integration`); `spoken-language-model`, `speech-to-speech`, `multilingual-tts`, `streaming-tts`, `subjective-evaluation` | `multilingual-tts`: own system trained on zh+en, generated speech evaluated in both (Tables 1, 2, 5, 6). `streaming-tts`: chunk-interleaved generation, speedup measured (Table 10); the page uses only the speedup ratios because absolute "Latency(s)" values (hundreds) are undefined, verified in the PDF. Inherited CosyVoice decoder/HiFi-GAN: no slugs. |
| 24 | `2604.15710` VoxMind (ACL `2026.acl-long.459`) | moderate (`engineering-integration`, `dataset-contribution`); `spoken-language-model`, `speech-to-speech` | "Beats Gemini-2.5-Pro" holds on Overall only; per-column wins and losses on the page. Overall formula (mean of 10 columns, FC x20) marked as the page's own arithmetic; verified (745.74/10 = 74.57). SLAM-Omni linked as `2025.findings-acl.115` (the cited version); the pair is already tracked in BACKLOG.md. |

- Corpus at **1,084** pages. Q3: 57 ingested, 339 accepted remaining (338 in the sweep), 231
  rejected (after the #22 rejection). Corpus-wide ingest health: PASS, 0 errors, 1,167 warnings (unchanged baseline).

### Session 2026-11-13: Q3 sweep batch 7 (batch A of 4)

Session order (user): ingest oldest first, parse of the 19 Q4 2026 records deferred. 16 papers
pre-selected chronologically (A: #1-#4 Vagdhenu + three ACL; B: #5-#8 UniSonate, AffectCodec
(Shi), FC-TTS, long-form benchmark; C: #9-#12 ImmersiveTTS, privacy prosody, UniVocal, LuxEmo;
D: #13-#16 IWAENC codec `2607.01865`, GRAFT `2607.02633`, `2609.13150`, NouveauVoice
`2607.03985`). Pre-flight decisions (user, 2026-11-13): `2604.17358` accepted under the turn-taking
precedent; `2607.02214` SpeechCombine re-dated to ICML (2026-07-06, arXiv PDF stays the source,
`url_peer_reviewed` -> OpenReview), so it left the window and NouveauVoice took #16. Pre-flight
notes: UniSonate is InstructAudio's (`2511.18487`) follow-up, not a duplicate; NouveauVoice follows
SpeakerVAE `2511.07135` (same authors, different system); `2607.01865` "Accepted for IWAENC 2026"
is unverified, ingest the preprint. #2-#4 switched with `use_peer_reviewed.py` (explicit ACL flags)
and re-parsed (3 done, 0 failed, 13 min); ACL notice confirmed on page 1 of all three PDFs.
Actual IDs match #1-#4 (4 launches).

| # | ID | Result | QC catches and fixes |
|---|---|---|---|
| 1 | `2608.26146` Vagdhenu (Q2 straggler, arXiv) | low (`engineering-integration`, `negative-result`); `flow-matching`, `prosody-control`, `speaker-adaptation`, `gan-vocoder` | No `subjective-evaluation`: only expert single-listener MOS estimates (Table 1 caption), stated on the page. `gan-vocoder` for the fine-tuned BigVGAN. No `zero-shot-tts` (voice in fine-tuning data), no `multilingual-tts` (many scripts transliterated into one language). Parler-TTS and CosyVoice links verified as the paper's own citations. Clean. |
| 2 | `2604.17358` Still Between Us? (ACL `2026.acl-long.1902`) | moderate (`dataset-contribution`, `empirical-benchmark`, `evaluation-contribution`); `spoken-language-model`, `evaluation-metrics` | Page adds `task: evaluation` (benchmark plus RSF/OH metrics validated against humans, Table 8); index row carries both. No `subjective-evaluation` (humans rated text responses). Card label `ACL · 2026 · Conference` follows existing ACL pages (the prompt's "ACL 2026" was wrong). Tables 2-6, 8 verified in the PDF. Clean. |
| 3 | `2604.17852` LLM-Codec (ACL Findings `2026.findings-acl.1308`) | moderate (`engineering-integration`, flagged); `neural-codec`, `spoken-language-model` | Verified the page's Limitations-vs-ablation note in the PDF (Limitations says per-component learnability is not ablated; Tables 3-4 report it) and the 50.7% random-init SALMon figure. Table 2 headers rebuilt from the PDF. **Prompt error:** my prompt said a new training objective is not `architectural-novelty`, contradicting the SKILL.md type table; corrected for later prompts; type queued. |
| 4 | `2604.18159` FreezeEmpath (ACL Findings `2026.findings-acl.846`) | moderate (`engineering-integration`); 6 slugs (cap): `spoken-language-model`, `speech-to-speech`, `emotion-synthesis`, `autoregressive-codec-tts`, `multilingual-tts`, `subjective-evaluation` | **Fixed:** LLaMA-Omni 2 Wiki Connections link `2505.02625` -> `2025.acl-long.912` (intended canonical per BACKLOG.md). Human raters judged speech responses (5 raters x 20 samples, Figure 4), so `subjective-evaluation` holds. Table 1 VStyle rows rebuilt by the agent and verified cell by cell. Cap flag queued. |

- New recurring-issue candidate: a session prompt line contradicted the SKILL.md type definitions
  (training objective counted as non-architectural). Copy type guidance from the SKILL.md table.
- Corpus at **1,088** pages. Q3: 60 ingested, 336 accepted remaining (335 in the sweep), 231
  rejected. Q2: 175 ingested, 2 accepted (held). Corpus-wide ingest health: PASS, 0 errors,
  1,167 warnings (unchanged baseline).

### Session 2026-11-13: Q3 sweep batch 8 (batch B of 4)

LLM-Codec queue item resolved first (`architectural-novelty`, Figure 1 added). #5-#8 switched to
their ACL versions with `use_peer_reviewed.py` (explicit ACL flags) and re-parsed (4 done, 0
failed, about 22 min); ACL notice, title and authors confirmed on page 1 of all four PDFs. UniSonate's
ACL parse has 48 references vs 59 in the preprint: the camera-ready genuinely trimmed
self-citations (SecoustiCodec, Cui et al. absent from the ACL PDF), not a parse loss. Actual IDs
match #5-#8 (4 launches). Agent runtimes: 67 min (UniSonate), 14, 12 and 5 min.

| # | ID | Result | QC catches and fixes |
|---|---|---|---|
| 5 | `2604.22209` UniSonate (ACL `2026.acl-long.1293`) | moderate (`architectural-novelty`, Figure 2); `flow-matching`, `instruction-conditioned-tts`, `emotion-synthesis`, `multilingual-tts`, `subjective-evaluation` | Predecessor bullet to InstructAudio `2511.18487`. `authors` follow the ACL page (13; metadata `authors_full` lists 14). Warning (token injection and curriculum not ablated; joint-training ablation cannot separate SFX from music data) verified against Tables 6-7. Table 2 cells verified in the PDF. `singing` flag queued. |
| 6 | `2605.11098` AffectCodec, Shi et al. (ACL Findings `2026.findings-acl.442`) | moderate (`architectural-novelty`, Figure 1); `neural-codec`, `emotion-synthesis`, `self-supervised-speech` (frozen HuBERT in the method), `autoregressive-codec-tts`, `subjective-evaluation` | Not linked to Meng et al. `2605.23373` (neither cites the other). Three reporting inconsistencies on the page verified in the PDF (§4.3 WER 5.75->5.18 not in Table 5; "highest UTMOS" on EmoVoice-DB vs CosyVoice 2 4.42; MUSHRA 90.71 vs 90.26). Garbled Table 5 and shifted appendix table numbers resolved by the agent. Task-scope flag queued. |
| 7 | `2605.24618` FC-TTS (ACL `2026.acl-long.173`) | moderate (`architectural-novelty`, Figure 1); `flow-matching`, `zero-shot-tts`, `prosody-control`, `disentanglement`, `subjective-evaluation` | `VC` dropped from the page `task` (no conversion of input speech; index row follows the page, metadata `task` untouched as on #2). Table 3 vs Table 5 RAVDESS gap and the Appendix D.3 ABX question wording verified in the PDF. `disentanglement` flag queued. |
| 8 | `2605.28618` SwanBench-Speech (ACL Findings `2026.findings-acl.112`) | moderate (`empirical-benchmark`, `evaluation-contribution`); `evaluation-metrics` (metrics validated against human ratings, SRCC), `subjective-evaluation` (expert listeners rate output audio) | Three prose-vs-table problems verified in the PDF (F5-TTS hierarchy 2.77 above 4 of 7 open-source AR systems; CosyVoice-3 reverb 2.26 better than CosyVoice-2 2.35; contradictory D.1 timbre thresholds). Commercial systems linked only via the paper's own citations, worded as such. MoonCast `2503.14345` is a legacy dedup pointer (NeurIPS record `wiki_page_id` set), not a defect. |

- Corpus at **1,092** pages. Q3: 64 ingested, 332 accepted remaining (331 in the sweep), 231
  rejected. Corpus-wide ingest health: PASS, 0 errors, 1,167 warnings (unchanged baseline).

### Session 2026-11-13: Q3 sweep batch 9 (batch C of 4)

Batch B queue items resolved first (AffectCodec task scope, FreezeEmpath cap, UniSonate `singing`,
FC-TTS `disentanglement`: all kept). #9-#11 switched to their ACL versions with
`use_peer_reviewed.py` and re-parsed (3 done, 0 failed); ACL notice confirmed on all three PDFs.
#12 LuxEmo (arXiv, no switch) was ingested first while the parse ran (same date, order within
2026-07-02 only). Actual IDs match #9-#12 (4 launches). Agent runtimes: 2.5, 48, 18 and 30 min.

| # | ID | Result | QC catches and fixes |
|---|---|---|---|
| 12 | `2606.31947` LuxEmo (arXiv) | low (`dataset-contribution`, `empirical-benchmark`, flagged); `emotion-synthesis`, `subjective-evaluation`, `speaker-adaptation` | `multilingual` dropped from `task` (single-language adaptation). Off-the-shelf vs author-adapted systems separated (Qwen3 FT, kNN TTS adapted). Figure 2 values checked against the image; the text's "GradTTS (de) highest LuxASR WER" holds only among zero-shot systems (1.72 vs kNN 1.81, Qwen3 FT 13.26), and emotion accuracy / Krippendorff's alpha are announced but never reported: both verified. Qwen3 FT not linked to Qwen3-TTS (no citation). |
| 9 | `2605.30965` ImmersiveTTS (ACL `2026.acl-long.1774`) | moderate (`architectural-novelty`, Figure 1); `flow-matching`, `self-supervised-speech` (WavLM-Large REPA target), `zero-shot-tts` (flagged), `subjective-evaluation` | Table 1 verified in the PDF; Docling dropped the ± signs in Tables 4-5, resolved by the agent. Losses to the CosyVoice2+TangoFlux cascade reported in full. No `instruction-conditioned-tts` (prompt describes only the scene). |
| 10 | `2606.00407` Privacy-preserving prosody (ACL short `2026.acl-short.26`) | low (`architectural-novelty`, Figure 1); `self-supervised-speech`, `disentanglement` (gradient-reversal speaker loss + speaker-normalized targets, 2x2 ablation, Table 2) | Accepted in triage; page states no speech is generated. Tables 1-2 verified in the PDF. Type follows the LLM-Codec decision (new training objective); `task: [TTS]` vocabulary gap queued. |
| 11 | `2606.01677` UniVocal (ACL `2026.acl-long.1452`) | moderate (`architectural-novelty`, `dataset-contribution`, `evaluation-contribution`, Figure 2); 6 slugs: `singing`, `autoregressive-codec-tts`, `flow-matching`, `emotion-synthesis`, `evaluation-metrics`, `subjective-evaluation` | No `multilingual-tts` ("code-switching" is speech/singing mode switching, all English). Gemini mode-switch judge validated against human annotators (verified in the PDF). Cap flag queued. |

- Corpus at **1,096** pages. Q3: 68 ingested, 328 accepted remaining (327 in the sweep), 231
  rejected. Corpus-wide ingest health: PASS, 0 errors, 1,167 warnings (unchanged baseline).

### Session 2026-11-13: Q3 sweep batch 10 (batch D of 4)

Batch C queue items left open by the user until session end. All four papers are arXiv (no
switch, no re-parse); no prior-publication notice on any page 1. Actual IDs match #13-#16 (4
launches); #13 written but held at the scope check. Agent runtimes: 29, 8, 3 and 2.5 min.

| # | ID | Result | QC catches and fixes |
|---|---|---|---|
| 13 | `2607.01865` SFI-layer codec (arXiv; "Accepted for IWAENC 2026" unverified) | **held: scope** | Environmental sound only (CochlScene), confirmed in the parse. Page written because the prompt omitted the stop rule; held without cleanup. Queued with a reject recommendation. |
| 14 | `2607.02633` GRAFT (arXiv) | moderate (`architectural-novelty`, `evaluation-contribution`, Figure 2); `autoregressive-codec-tts`, `multilingual-tts` (5 languages trained and evaluated), `subjective-evaluation` | **Fixed:** removed `evaluation-metrics` (D-PER/WS never validated against human judgment). `zero-shot-tts` and `disentanglement` omitted per rules; vocabulary gap (pronunciation control) queued. |
| 15 | `2609.13150` Reference-free metrics as evaluators and rewards (arXiv) | moderate (`empirical-benchmark`, `evaluation-contribution`, `negative-result`); `evaluation-metrics`, `subjective-evaluation` (own 30-rater Elo test), `rlhf-speech` (own GSPO runs), `autoregressive-codec-tts` (RL-trained Qwen3-TTS policy) | Table II and Table V Elo values verified in the PDF; per-corpus rankings, not a single winner. "De facto" from the abstract not repeated. |
| 16 | `2607.03985` NouveauVoice (arXiv) | low (`engineering-integration`); `voice-conversion` | Linked to SpeakerVAE `2511.07135` as earlier work by the same group (not cited by the paper, stated). GMM baseline wins on FACodec privacy, reported. §IV-A "uninformed" vs §V-A "semi-informed" attacker mismatch verified. Table I verified. |

- **Recurring issue confirmed:** the standing prompt dropped a protocol rule (the scope stop rule
  for #13; earlier today the training-objective type line). Both restored. Copy the standing
  block verbatim, do not rewrite it per paper.
- Corpus at **1,099** pages (index rows; 1,100 page files including the held #13). Q3: 71
  ingested, 325 accepted remaining (324 in the sweep, incl. held #13), 231 rejected.
  Corpus-wide ingest health: PASS, 0 errors, 1,167 warnings (unchanged baseline).

### Session 2026-11-14: Interspeech bulk switch, pre-flight, Q3 sweep batch 11

Step 0 done first: all 65 arXiv-canonical Interspeech 2026 records switched to ISCA and re-parsed
(65 done, 0 failed; see Resume Here step 0). Pre-flight of 16 (user-confirmed with decisions
A-C): ReGen `2607.09134` re-dated to ICML (07-10 -> 07-06); SPECOM codec `2607.05250` re-dated to
the LNCS proceedings date (2026-09-19, Springer PDF paywalled, ingest the preprint); DAFx
`2607.13278` switched to the DAFx26 proceedings PDF and re-parsed (2026-09-01); AgentSteerTTS
gained `url_preprint` (arXiv `2605.17583`). **A (user): `icml-2026-icMRkTnuU7` is the retitled
ICML version of ingested MOSS-Audio-Tokenizer `2602.10934`** (identical 10 authors, CAT renamed
TAC): later-version duplicate, rejected; `2602.10934` (in no claim YAML) re-dated Q1 -> Q3
(2026-07-06, venue ICML) with page note (Q1 manifest 116 -> 115). **B (user): `2607.16870`
speaker-inversion paper accepted.** **C (user): Re-Sonance `2607.17615` NCMMSC 2025 unverified,
ingest the preprint at 07-20.** **ICML card (user, 2026-11-14):** SpeechCombine and ReGen, whose
arXiv PDF is the ICML camera-ready and whose OpenReview PDF is gated, are presented as the ICML
version (venue ICML, `url` OpenReview, `url_preprint` arXiv, card `ICML · 2026 · Conference`,
no italic note). Actual IDs match #1-#4 (4 launches). Agent runtimes: 2.5, 2.5, 3.5 and 3 min.

| # | ID | Result | QC catches and fixes |
|---|---|---|---|
| 1 | `2609.04222` GEPARD (arXiv tech report) | moderate (`engineering-integration`); `autoregressive-codec-tts`, `streaming-tts`, `zero-shot-tts`, `rlhf-speech` | **Fixed:** `related_papers` IDs unquoted (floats); quoted. Index `task` follows the page (`[TTS]`, filter had `TTS, SCA`). No `multilingual-tts` (5 training languages, English-only evaluation); no `subjective-evaluation` (MOS of unstated provenance kept out of metrics). Tables 5-6 and the §5.5 stress table (rebuilt from the PDF) verified. |
| 2 | `2607.01345` TurnNat (arXiv) | low (`evaluation-contribution`); `evaluation-metrics` | No `subjective-evaluation` (raters judged edited human-human clips), no `speech-to-speech` (`2606.31055` rule). LLaMA-Omni linked at its page `2409.06666` (legacy pointer). Clean. |
| 3 | `2607.02214` SpeechCombine (ICML, arXiv camera-ready) | moderate (`engineering-integration`, `conceptual-contribution`); `spoken-language-model`, `speech-to-speech` (cascade voice assistant), `prosody-control`, `emotion-synthesis`, `instruction-conditioned-tts` | Two paper inconsistencies on the page verified in the PDF (Table 2 vs Table 5 at λ = 0.85; SDQA named in §4.2 but absent from Table 1). Clean. |
| 4 | `2607.04941` DuplexChat (arXiv, "submitted" to SLT demo) | moderate (`dataset-contribution`, `engineering-integration`); `related_concepts` empty | Table III verified. No model trained, so no slug qualifies (empty on the `2604.11803` precedent); queued. |

- Corpus at **1,103** pages. Q3 (by canonical date): 76 ingested (incl. the re-dated MOSS page),
  319 accepted, 233 rejected.

### Session 2026-11-14: Q3 sweep batch 12

Actual IDs match #5-#8 (4 launches). Agent runtimes: 3, 9.5, 6 and 2.5 min.

| # | ID | Result | QC catches and fixes |
|---|---|---|---|
| 5 | `2607.05365` SPEARBench (arXiv) | low (`evaluation-contribution`, `empirical-benchmark`); `spoken-language-model`, `speech-to-speech` (7 dialogue models' spoken answers measured) | **Fixed:** removed `evaluation-metrics` and its bullet (dialectal entrainment/variance measures proposed but never validated against human judgment; GRAFT precedent). Table III values verified in the PDF. |
| 6 | `2607.09134` ReGen (ICML, arXiv camera-ready) | moderate (`architectural-novelty`, Figure 1); `flow-matching`, `neural-codec`, `zero-shot-tts`, `self-supervised-speech` (MMS features in the decoder), `gan-vocoder` (adversarial stage ablated, Table 4), `subjective-evaluation` (20 AMT raters) | Agent rebuilt Docling's shifted/mislabelled Tables 4-9 from the PDF; Table 7 spot-checked. Figure viewed. Clean. |
| 7 | `icml-2026-hgKQemfVbS` AgentSteerTTS (ICML) | moderate (`architectural-novelty`, Figure 4); `instruction-conditioned-tts`, `emotion-synthesis`, `disentanglement` (Table 3 "w/o Adv. Disentanglement" verified), `subjective-evaluation` | IndexTTS and IndexTTS2 are separate Table 2 baselines (both links correct). DMOS = SMOS for every baseline verified in the PDF (stated on the page). Queued: MOS with no rater description. Side thread: the speech-LM survey has two ingested pages, `2025.acl-long.682` and `2410.03751`, neither marked duplicate (add to the `BACKLOG.md` duplicate-pairs item). |
| 8 | `2607.06054` BlueMagpie-TTS (arXiv) | low (`engineering-integration`); `multilingual-tts` (code-switched synthesis), `flow-matching`, `subjective-evaluation` (10 listeners) | **Fixed:** `diffusion-tts` -> `flow-matching` for the jointly fine-tuned VoxCPM2 LocDiT stack (HoliDubber precedent; `architecture` keeps `diffusion`). The arXiv listing abstract (metadata: nine tokenizers, WER) differs from the only PDF version, v1 (eight tokenizers, CER only); the page follows the v1 PDF. CER values verified. |

- Corpus at **1,107** pages.

### Session 2026-11-14: Q3 sweep batch 13

Actual IDs match #9-#12 (4 launches). Agent runtimes: 42, 26, 4 and 2.5 min.

| # | ID | Result | QC catches and fixes |
|---|---|---|---|
| 9 | `2607.06461` WordVoice (arXiv) | moderate (`architectural-novelty`, `dataset-contribution`, Figure 3); `prosody-control`, `autoregressive-codec-tts`, `flow-matching`, `multilingual-tts` (zh+en trained and evaluated), `subjective-evaluation` (20 raters) | Backbone is CosyVoice 3 (LLM from Qwen2.5-0.5B, trained). No `disentanglement` (separate embeddings, no mechanism), no `instruction-conditioned-tts` (label controls), no `zero-shot-tts` (unseen speakers not established). Tables 3-5 spot-checked; figure viewed. Clean. |
| 10 | `2607.06027` Fréchet distance loss (arXiv) | moderate (`architectural-novelty`, Figure 1); `flow-matching` (LoRA-fine-tuned VoxCPM2), `zero-shot-tts` (Seed-TTS test-en), `self-supervised-speech` (wav2vec 2.0 inside the loss), `subjective-evaluation` (13 listeners) | Warning states checkpoint selection on the test set and no supervised-LoRA-only control. Tables II and V spot-checked. Clean. |
| 11 | `2607.12706` AutoSIFT (arXiv) | moderate (`architectural-novelty`, Figure 1); `flow-matching` (own FM-DiT), `disentanglement` (alignment loss ablated, Table 1), `instruction-conditioned-tts`, `emotion-synthesis`, `multilingual-tts`, `subjective-evaluation` | Tables 1-2 spot-checked. Clean. |
| 12 | `2607.16870` speaker inversion on speech-LM tokens (arXiv; scope accepted by the user) | moderate (`empirical-benchmark`, `engineering-integration`); `spoken-language-model`, `neural-codec` (token interfaces of Moshi/Mimi, Higgs3, Kimi-Audio, Qwen3-Omni are the object of study) | Table IV minDCF jump (0.6670 / 0.4050 / 0.0885 at 1/2/3 s) verified in the PDF, reported as written. Queued: no task term for privacy attacks (`[SCA]` used). |

- Corpus at **1,111** pages.

### Session 2026-11-14: Q3 sweep batch 14

Actual IDs match #13-#16 (4 launches); the 16-paper list is complete (16/16). Agent runtimes:
2.5, 3, 3 and 3 min.

| # | ID | Result | QC catches and fixes |
|---|---|---|---|
| 13 | `2607.18662` Staged depth-pruning distillation, Hindi (arXiv, single author) | low (`engineering-integration`); `flow-matching` | **Fixed:** `organization: null` -> "Independent Researcher" (index and card convention, e.g. `2026.nlpaics-1.18`). Teacher IndicF5 has no page; F5-TTS linked at `2025.acl-long.313`. Index task follows the page (`[TTS]`, filter had `multilingual`). Table 4 spot-checked. |
| 14 | `2607.17544` X-Translator (arXiv) | moderate (`engineering-integration`, `evaluation-contribution`); `speech-to-speech`, `speaker-adaptation` (prompt routing over frozen X-Voice, stated) | **Fixed:** removed `evaluation-metrics` and its bullet (long-gap and purity metrics never validated against human judgment; GRAFT/SPEARBench precedent). UniSS linked at its canonical page `iclr-2026-5o0ZvYzh6B`. Table 2 spot-checked. |
| 15 | `2607.17615` Re-Sonance (arXiv; NCMMSC 2025 unverified, user decision C) | low (`engineering-integration`); `speech-to-speech` (cascade), `subjective-evaluation` (20 listeners) | Page `task: [TTS]`, not the filter's `VC` (no measured conversion of the input voice); index follows the page. Table 2 deltas verified as absolute differences. |
| 16 | `2607.17900` Harness TTS (arXiv) | low (`engineering-integration`); `instruction-conditioned-tts` | No `subjective-evaluation` (Gemini judge only); frozen CosyVoice3/VoxCPM2 executors do not earn slugs. Routing table spot-checked. |

- Corpus at **1,115** pages. Q3 (by canonical date): 88 ingested, 307 accepted, 233 rejected.
  Corpus-wide ingest health: PASS, 0 errors, 1,167 warnings (unchanged baseline); metadata PASS.

### Session 2026-11-15: pre-flight of 20 (four batches of 5)

User (2026-11-15): 20 papers in four batches of 5; Q2 holds lifted and StellarTTS included in the
run. Pre-flight decisions (all user-confirmed as recommended):
- `2606.12940` Self-Guidance re-dated to ICML (06-11 -> 07-06, Q2 -> Q3; OpenReview duplicate
  `icml-2026-druaDr7zNI`; PMLR line on page 1, so presented as the ICML version from the arXiv PDF, card `ICML · 2026 · Conference`, no note).
- `2606.13006` Emo-LiPO switched to the IJCAI 2026 proceedings PDF (paper 652; conference
  2026-08-15, Q2 -> Q3) and re-parsed; arXiv parse in `preprint/`. Q2 now has 0 accepted.
- `2607.19859` StellarTTS re-dated to ASRU 2025 (2025-12-06, Q4 2025); preprint is the source.
- **A:** ACM MM 2026 `2607.24430`, `2607.26541`, `2607.15755` re-dated to the proceedings date
  2026-11-09 (Q3 -> Q4 2026); they join the Q4 2026 queue.
- **B:** `2607.12725` Neural Morphing rejected (no speech; `2607.01865` precedent).
- **C:** `2608.03011` (extended TASLP-submitted version of DAIEN-TTS `2509.14684`, which is in 5
  claim YAMLs) gets its own Q3 page, cross-linked both ways (VibeVoice precedent).
- Unverified acceptances stay on arXiv dates: IWAENC `2607.24323`, ICME `2608.03021`; submitted:
  IberSPEECH `2607.26742`, CSL `2608.02235`. Triage-accepted (no scope stop): `2608.06409`.

| # | ID | # | ID | # | ID | # | ID |
|---|---|---|---|---|---|---|---|
| 1 | `2606.12940` | 6 | `2607.26742` | 11 | `2608.00545` | 16 | `2608.03011` |
| 2 | `2607.09530` | 7 | `2607.27768` | 12 | `2608.00722` | 17 | `2608.03021` |
| 3 | `2607.19859` | 8 | `2607.29363` | 13 | `2608.01119` | 18 | `2608.03215` |
| 4 | `2607.23938` | 9 | `2026.sigdial-1.14` | 14 | `2608.02235` | 19 | `2606.14750` |
| 5 | `2607.24323` | 10 | `2026.sigdial-1.18` | 15 | `2608.06409` | 20 | `2606.13006` |

### Session 2026-11-15: Q3 sweep batch A (#1-#5)

Actual IDs match #1-#5 (5 launches). Agent runtimes: 3, 3, 4.5, 4 and 3 min.

| # | ID | Result | QC catches and fixes |
|---|---|---|---|
| 1 | `2606.12940` Self-Guidance (ICML 2026) | moderate (`architectural-novelty`); `neural-codec`, `autoregressive-codec-tts`, `subjective-evaluation` | **Fixed:** agent found the PMLR 306 line on page 1 that pre-flight missed (Docling drops the footnote), so the page was switched to the ICML presentation (venue ICML, `url` OpenReview, `url_preprint` arXiv, card `ICML · 2026 · Conference`, note removed; metadata and log corrected). Verified the MCD discrepancy across Tables 2/5/10 in the PDF; "the two tables" reworded. Flag queued (`autoregressive-codec-tts` on a probe). |
| 2 | `2607.09530` FreyaTTS (arXiv) | low (`engineering-integration`); `flow-matching`, `speaker-adaptation`, `subjective-evaluation` | `multilingual` dropped by the agent (Turkish only); org "Independent Researcher" ("Freya Team", no affiliation). MOS and efficiency cells spot-checked. Two flags queued. |
| 3 | `2607.19859` StellarTTS (arXiv; ASRU 2025, Q4 2025) | moderate (`architectural-novelty`); now 6 slugs | **Fixed:** added `autoregressive-codec-tts` (masked codec-token transformer tagged `autoregressive-LM`; MaskGCT/SoundStorm page precedent) with a concept bullet. Page 1 has only the IEEE accepted-manuscript notice: ingested as preprint with link and note; presentation question queued. `prosody-control` flag queued. |
| 4 | `2607.23938` Qwen-Audio-3.0-TTS (arXiv) | moderate (`engineering-integration`, `evaluation-contribution`); 6 slugs | `task: [TTS]` with `multilingual-tts`, consistent with Qwen3-TTS/CosyVoice 3/VoxCPM2 pages. Superlatives checked (SIM 0.847, TN 68.7/65.7, instruction 78.94/80.45). Significance flag queued. |
| 5 | `2607.24323` Revisiting Vocos (arXiv; IWAENC unverified) | moderate; `gan-vocoder`, `subjective-evaluation` | Org order verified on PDF page 1 (Docling had misnumbered affiliations). Table 2 cells spot-checked. Type flag queued (`empirical-benchmark`). |

- Corpus at **1,120** pages. Q3 (by canonical date): 92 ingested, 300 accepted, 234 rejected; Q2 0 accepted;
  Q4 2026 22 accepted (incl. the 3 ACM MM re-dates). Corpus-wide ingest health: PASS, 0 errors, 1,167
  warnings (unchanged baseline); metadata PASS.
- New recurring issue: a PMLR/proceedings footnote absent from the Docling text (pre-flight grepped
  `paper.md`); check page 1 of the PDF with `pypdfium2` instead.

### Session 2026-11-15: Q3 sweep batch B (#6-#10)

Actual IDs match #6-#10 (5 launches). Agent runtimes: 3, 4, 4.5, 2.5 and 2 min.

| # | ID | Result | QC catches and fixes |
|---|---|---|---|
| 6 | `2607.26742` Face-to-speech (arXiv; IberSPEECH submitted) | **low** (`architectural-novelty`); `zero-shot-tts` (held-out LRS3 identities, Vclip precedent), `diffusion-tts` (frozen StyleTTS 2, stated) | **Fixed:** level moderate -> low (automatic-only evaluation, 24 held-out English speakers; Sarashina rule) and Field Significance reworded. `multilingual-tts` correctly omitted (English-trained adapter, inference-only Spanish). |
| 7 | `2607.27768` VocalRender (arXiv) | moderate (`engineering-integration`); `singing`, `flow-matching`, `subjective-evaluation` | Docling Tables 2-3 rebuilt by the agent from the PDF; Table 1 cells spot-checked. Continuous-latent AR question queued with #8. |
| 8 | `2607.29363` Locodec + MP-ELD (ByteDance Seed) | moderate (`architectural-novelty`); `autoregressive-codec-tts`, `flow-matching`, `neural-codec`, `multilingual-tts` | Docling Table 4 rebuilt by the agent; Table 5 cells spot-checked. `dots.tts` `2606.07080` accepted-but-unwritten: kept in `related_papers`, unlinked. Flag queued. |
| 9 | `2026.sigdial-1.14` Ping-Ponder (SIGDIAL 2026) | low (`engineering-integration`); `speech-to-speech` (cascade) | In scope as a cascade spoken dialogue system (Phoenix-VAD precedent). **Fixed:** frontmatter `venue: "SIGDIAL 2026"` -> `workshop` (convention: card names the workshop, metadata keeps the placeholder). |
| 10 | `2026.sigdial-1.18` CrossOracle (SIGDIAL 2026 demo) | low (`engineering-integration`); `speech-to-speech`, `streaming-tts` | **Fixed:** removed an unsourced aside on the FastSpeech 2 bullet (general knowledge, not the paper). `streaming-tts` flag queued. |

- Corpus at **1,125** pages. Q3 (by canonical date): 97 ingested, 295 accepted, 234 rejected.
  Corpus-wide ingest health with `--wiki-dir` on the content-ingest worktree: PASS, 0 errors, 1,167
  warnings over 1,125 pages (unchanged baseline); metadata PASS. Note: `health_check.py` without
  `--wiki-dir` reads the stale `wiki/` submodule (1,099 pages checked at batch A); always pass it.

### Session 2026-11-15: Q3 sweep batch C (#11-#15)

Actual IDs match #11-#15 (5 launches). Agent runtimes: 2.5, 2.5, 3, 3 and 3 min.

| # | ID | Result | QC catches and fixes |
|---|---|---|---|
| 11 | `2608.00545` Voice-control audit (UESTC / Monash) | low (`evaluation-contribution`, `empirical-benchmark`); `instruction-conditioned-tts`, `evaluation-metrics`, `subjective-evaluation` | Audited systems linked (CosyVoice 3, VoxCPM2, Fish Audio S2 `2603.08823` via its cited arXiv ID). Cells spot-checked. `evaluation-metrics` flag queued. |
| 12 | `2608.00722` ECCD (HIT / ZJU) | moderate (`architectural-novelty`, new inference procedure); `autoregressive-codec-tts`, `zero-shot-tts`, `subjective-evaluation` | Four frozen base models (CosyVoice2/3, Llasa, GLM-TTS) stated; `multilingual-tts` omitted (inference-only). Rejected `2509.19852` kept out. Cells spot-checked. |
| 13 | `2608.01119` JoyAI-Talker (JD.com) | moderate (`engineering-integration`); `spoken-language-model`, `speech-to-speech`, `rlhf-speech` (DPO on the speech LM) | `TTS` task and all Talker-side slugs omitted: synthesis is never evaluated (stated in a warning). Table 5 checked against the PDF. |
| 14 | `2608.02235` Urdu domain TTS benchmark (FAST-NUCES) | low (`empirical-benchmark`); `subjective-evaluation` | Agent wrote eight prose-vs-table discrepancies onto the page; **all verified** against the PDF (Indic-Parler "highest" similarity 0.6312 < Edge 0.6329; F0 "four of five" vs three; MMS "worst on MCD in every domain"; ABX system naming and 87.5-88.9% vs Table 5). Docling table numbers shifted; page uses the paper's. |
| 15 | `2608.06409` Speech-LM diagnostic ladder (UConn / UT Austin; triage-accepted) | **low** (`evaluation-contribution`); `spoken-language-model` | **Fixed:** level moderate -> low (two authors, one task, two acted English corpora, automatic only). Org from the page-1 footnote (Docling dropped it). Phi-4-MM linked to `2503.01743` on the evaluated checkpoint `Phi-4-multimodal-instruct`. |

- Corpus at **1,130** pages. Q3 (by canonical date): 102 ingested, 290 accepted, 234 rejected.
  Corpus-wide ingest health (`--wiki-dir` content-ingest): PASS, 0 errors, 1,167 warnings; metadata PASS.

### Session 2026-11-15: Q3 sweep batch D (#16-#20)

Actual IDs match #16-#20 (5 launches); the 20-paper list is complete (20/20, sweep-checked: status,
one index row and one log line each). Agent runtimes: 49, 3, 3, 47 and 29 min.

| # | ID | Result | QC catches and fixes |
|---|---|---|---|
| 16 | `2608.03011` DAIEN-TTS journal extension (USTC / NII; TASLP submitted) | moderate (`architectural-novelty`); `flow-matching`, `zero-shot-tts`, `disentanglement`, `subjective-evaluation` | Own page per decision C; **reverse link added** on DAIEN-TTS `2509.14684` (Wiki Connections bullet, `related_papers`; `review` line in `wiki/log.md`). Text-vs-table mismatch on the page (fine-tuning "improves all metrics" while WER 10.05 -> 10.65 and F5-TTS MOS 3.40 > 3.38) verified in the PDF. |
| 17 | `2608.03021` MeloCodec (BUPT / Li Auto; ICME unverified) | moderate (`architectural-novelty`); `neural-codec`, `singing`, `disentanglement`, `prosody-control`, `subjective-evaluation` | Table I cells checked. `disentanglement` flag queued (recommend drop). |
| 18 | `2608.03215` GROW (SJTU et al.) | moderate (`architectural-novelty`); `rlhf-speech`, `flow-matching`, `zero-shot-tts`, `multilingual-tts` (EN+ZH trained and evaluated) | DiTAR reproduction linked; Docling-dropped Seed-ZH SIM column recovered by the agent; Table 1 cells checked. |
| 19 | `2606.14750` Pixel-TTS (IIT Madras / MBZUAI; arXiv v2) | moderate (`architectural-novelty`); 5 slugs incl. `self-supervised-speech` (HuBERT alignment loss in training, from ADMA) | Robustness and MOS numbers checked. |
| 20 | `2606.13006` Emo-LiPO (IJCAI 2026, proceedings version) | moderate; `rlhf-speech`, `emotion-synthesis`, `instruction-conditioned-tts`, `autoregressive-codec-tts`, `subjective-evaluation` | **Fixed:** type `architectural-novelty` -> `engineering-integration` (LiPO loss reused unchanged; new part is the preference-list recipe; GEPARD decision 2026-11-14), figure removed accordingly, Novelty Assessment reworded. Backbone is CosyVoice 1 (`2407.05407`). Tables 1-2 checked against the IJCAI PDF. |

- Corpus at **1,135** pages. Q3 (by canonical date): 107 ingested, 285 accepted, 234 rejected; Q2 has
  no accepted records left. Corpus-wide ingest health (`--wiki-dir`): PASS, 0 errors, 1,167
  warnings over 1,135 pages; metadata PASS.

### Session 2026-11-15: pre-flight of batch E (#21-#25, user: one more batch of five)

`2608.08286` ReLMCodec, `2608.08432` BAMU, `2606.07080` dots.tts (arXiv v2, revised report; author
overlap with `2608.02673` dots.tts.edit and `2605.29948` HoliTok, different systems), `2608.10405`
DoS attack on speech LMs (triage-accepted; `[SCA]` per the 2026-11-14 `2607.16870` decision),
`2608.10606` ASR-roundtrip masking (follow-up by the CN-NewsTTS Bench `2606.24714` author, not a
duplicate). No venue claims, no page-1 notices (checked on the PDFs), no title/author duplicates.

### Session 2026-11-15: Q3 sweep batch E (#21-#25)

Actual IDs match #21-#25 (5 launches). Agent runtimes: 40, 4, 7.5, 7.5 and 2 min.

| # | ID | Result | QC catches and fixes |
|---|---|---|---|
| 21 | `2608.08286` ReLMCodec (PKU / Tencent) | moderate (`architectural-novelty`, `evaluation-contribution`); `neural-codec`, `self-supervised-speech`, `autoregressive-codec-tts` (downstream EmoVoice probe), `subjective-evaluation` | Table 2 checked ("leads all codec rows" is the paper's own and holds). Accepted-but-unwritten PINT `2607.19033` and ContextCodec `2606.10591` kept unlinked. `subjective-evaluation` flag queued. |
| 22 | `2608.08432` BAMU (Tsinghua / Tencent / CCoM) | moderate (`architectural-novelty`, new inference procedure on frozen codecs); `neural-codec`, `subjective-evaluation` (30 listeners) | Speech-only evaluation confirmed. Block-size and Table 1 values checked. |
| 23 | `2606.07080` dots.tts (Xiaohongshu / SJTU; arXiv v2) | **high** (`architectural-novelty`, `engineering-integration`); 6 slugs incl. `autoregressive-codec-tts`, `neural-codec` (own AudioVAE, reconstruction-evaluated), `streaming-tts` | Org from the Contributors section (page 1 says only "dots.tts Team"). Seed-TTS-eval rows checked. **Linked** dots.tts from the Locodec page `2607.29363` (logged as `review`). Level flag queued. |
| 24 | `2608.10405` DoS attack on speech LMs (triage-accepted) | moderate (`architectural-novelty`, new attack objective); `spoken-language-model`, `speech-to-speech` | `task: [SCA]` per the 2026-11-14 decision. Org "Independent Researcher" (no affiliation on page 1; email domain only). Four prose-vs-table discrepancies **verified** in the PDF (17.26 vs 20.26 GB; Fig. 6 81% vs 0.84; semantic-loss "slightly improves"; appendix table numbers). |
| 25 | `2608.10606` ASR-roundtrip masking (NetEase Cloud Music) | low (`negative-result`, `evaluation-contribution`); `evaluation-metrics`, `subjective-evaluation` | Gap sign and cells checked. Level flag queued. |

- Corpus at **1,140** pages. Q3 (by canonical date): 112 ingested, 280 accepted, 234 rejected.
  Corpus-wide ingest health (`--wiki-dir`): PASS, 0 errors, 1,167 warnings over 1,140 pages; metadata PASS.

### Session 2026-11-15: pre-flight of batch F (#26-#30, user: one more batch of five)

`2608.06718` counterfactual audits of ALM judges (arXiv v2; same Boston University authors as TRACE
`2601.13742`, different paper), `2608.11593` Luna-TTS (VUI Labs), `2608.11650` Confucius4-TTS
(NetEase Youdao), `2608.11804` MiDashengLM-Gen (Xiaomi; triage-accepted), `2608.13613`
VoiceDesigner (author overlap with SpeechOp `iclr-2026-eLsEjjFODE`, different system). No venue
claims, no page-1 notices, no duplicates.

### Session 2026-11-15: Q3 sweep batch F (#26-#30)

Actual IDs match #26-#30 (5 launches). Agent runtimes: 3, 6, 3, 3 and 8 min.

| # | ID | Result | QC catches and fixes |
|---|---|---|---|
| 26 | `2608.06718` Counterfactual audits of ALM judges (Boston University) | **low** (`evaluation-contribution`, `empirical-benchmark`); `spoken-language-model`, `evaluation-metrics` | **Fixed:** level moderate -> low (single-language automated audit, as `2608.06409`); flag queued. TRACE `2601.13742` linked (cited). |
| 27 | `2608.11593` Luna-TTS (VUI Labs) | high (`architectural-novelty`, `empirical-benchmark`); `diffusion-tts` (masked discrete diffusion framing), 6 slugs | Seed-TTS-eval cells and Elo checked. Agent dropped `subjective-evaluation` at the 6-slot cap against the protocol's keep-evidence rule: queued with a swap recommendation. Chatterbox-Flash `2605.30748` accepted-but-unwritten kept unlinked. |
| 28 | `2608.11650` Confucius4-TTS (NetEase Youdao) | moderate (`engineering-integration`); 6 slugs | **Fixed:** removed Fish Audio S2 `2603.08823` from `related_papers` (the paper's reference is a 2024 commercial "Fish audio speech-2"; speculative product-to-model link). Session prompt wrongly suggested a `multilingual` task tag; the page correctly uses `[TTS]`. Cells checked. |
| 29 | `2608.11804` MiDashengLM-Gen (Xiaomi / SJTU; triage-accepted) | moderate (`engineering-integration`, `empirical-benchmark`); `flow-matching`, `multilingual-tts`, `emotion-synthesis` | **Fixed:** added DiTAR `2502.03930` to `related_papers` (linked in prose). Speech WER cells checked. Flag queued. |
| 30 | `2608.13613` VoiceDesigner (JHU / Adobe Research) | moderate (`architectural-novelty`); `instruction-conditioned-tts`, `flow-matching`, `zero-shot-tts`, `emotion-synthesis`, `subjective-evaluation` | Tables III/IV/VI cells checked. SpeechOp not linked (not cited). |

- Corpus at **1,145** pages. Q3 (by canonical date): 117 ingested, 275 accepted, 234 rejected.
  Corpus-wide ingest health (`--wiki-dir`): PASS, 0 errors, 1,167 warnings over 1,145 pages; metadata PASS.

### Session 2026-11-15: verification queue and close

All 17 queue items resolved one at a time (see the queue). Page changes: StellarTTS
`prosody-control` dropped; Revisiting Vocos type `[negative-result]` only; `2608.10606` low ->
moderate and `2608.06718` restored to moderate (both one-offs). Kept against the recommendation:
MeloCodec `disentanglement` (now a precedent) and Luna-TTS without `subjective-evaluation`. Rules
added to `docs/ingest-protocol.md`: continuous-latent `autoregressive-codec-tts`, IEEE accepted
manuscripts stay preprints, the `disentanglement` precedent, page-1 PDF check at pre-flight,
`--wiki-dir` on every health check, and three recurring issue classes. Session total: 30 pages
(sweep-checked: status, one index row and one log line each); corpus 1,145 pages.

### Session 2026-11-21: Q3 sweep batch G (#31-#35, two pre-flight rejections)

Pre-flight of the next five by canonical date (`2608.11590`-`2608.15369`): page 1 of each PDF read
with `pypdfium2` (no proceedings notices), title/author dedup clean. Scope decisions (user,
2026-11-21): FastThaiG2P `2608.12814` accepted at low (Phonikud precedent); S2Dialog `2608.14029`
(dialogue retrieval, no speech generated) and AudioTQ `2608.15369` (non-neural codec, SQNR only)
rejected, logged in `raw/pipeline_log.md`. The batch was refilled to five with `2608.15690` and
`2608.15910` (pre-flighted the same way). Actual IDs match the list (5 launches). Agent runtimes:
4, 2, 52, 3 and 78 min.

| # | ID | Result | QC catches and fixes |
|---|---|---|---|
| 31 | `2608.11590` CookVoice (UNSW Sydney / Dolby Laboratories) | moderate (`engineering-integration`); `flow-matching`, `singing`, `prosody-control`, `instruction-conditioned-tts`, `multilingual-tts`, `subjective-evaluation` | **Fixed:** author "Dai Jia" -> "Jia Dai" on the page (PDF page 1; metadata left as fetched). Table 2 rebuilt from the PDF by the agent; cells re-checked. `VC` dropped from the page task (no VC metrics). Type flag queued. |
| 32 | `2608.12814` FastThaiG2P (AWS) | low (`engineering-integration`); `related_concepts` empty | Lexicon (49k LLM entries, 78.8%) and 15x/2 ms claims checked in the text. Empty-slug flag queued. |
| 33 | `2608.13831` VoiceChat-TTS (NVIDIA) | moderate (`architectural-novelty`, `engineering-integration`); `autoregressive-codec-tts`, `streaming-tts`, `zero-shot-tts`, `speech-to-speech` | Task `[TTS, SCA]` follows CrossOracle `2026.sigdial-1.18`. Tables 1, 3 and 4 checked; figure-1 is the architecture diagram. Full-Duplex-Bench `2503.04721` linked though only v1.5 is cited (info item). |
| 34 | `2608.15690` Voice cloning for T2AV models (Kandinsky Lab) | moderate (`engineering-integration`); `diffusion-tts`, `speaker-adaptation`, `subjective-evaluation` | `zero-shot-tts` omitted (VCTK speakers not stated unseen, internal training data; `2606.05367` rule). Intro-vs-§2.1 model-size discrepancy (0.6B vs 3B) verified in the PDF. Table 1 rebuilt from the PDF; SECS tie on WavLM-centroid stated. Two flags queued. |
| 35 | `2608.15910` Iterative Self-Learning (no affiliation in the PDF) | moderate (`architectural-novelty`); `flow-matching`, `emotion-synthesis`, `prosody-control`, `subjective-evaluation` | Organization "Independent Researcher" per rule (funding note names Edinburgh/WASP): raised with the user. Tables II-IV cells checked; figure-1 checked. Type flag queued. |

- Corpus at **1,150** pages. Q3 (by canonical date): 122 ingested, 268 accepted, 236 rejected.
  Corpus-wide ingest health (`--wiki-dir`): PASS, 0 errors, 1,167 warnings over 1,150 pages.

### Session 2026-11-21: Q3 sweep batch H (#36-#40, two pre-flight rejections)

Pre-flight of the next five by canonical date. Scope decisions (user, 2026-11-21): `2608.19141`
Geometric Iterative Retrieval (ISMIR 2026 camera-ready; pooled speech+music codec restoration, no
speech-specific results) and `2608.19959` (SPSC 2026; human vs detector deepfake detection)
rejected, logged in `raw/pipeline_log.md`. The batch was refilled with `2608.16053` and
`2608.23791`. EmoTra-TTS is "Accepted to EMNLP 2026": ingested as the preprint per the standing
EMNLP decision. Actual IDs match the list (5 launches). Agent runtimes: 3, 6, 5, 3 and 5 min.

| # | ID | Result | QC catches and fixes |
|---|---|---|---|
| 36 | `2608.18661` X2Streaming-TTS (X Square Robot) | moderate (`architectural-novelty`, inference-only on Qwen3-TTS); `streaming-tts`, `autoregressive-codec-tts`, `subjective-evaluation` | Tables 1-4 cells checked; "identical model weights" confirmed (no training stage). `multilingual-tts` off (inference-only, `2606.25672` rule). Figure checked. |
| 37 | `2605.30748` Chatterbox-Flash (Resemble AI / SNU / KAIST) | moderate (`architectural-novelty`); `diffusion-tts`, `autoregressive-codec-tts`, `zero-shot-tts`, `streaming-tts`, `subjective-evaluation` | Text-vs-table discrepancy on the page verified against the PDF (§3.2 "trails only OmniVoice on WER" but OmniVoice-Emilia 1.57 and ZipVoice 1.64 < 1.67). Luna-TTS `2608.11593` now links it (was unlinked accepted-but-unwritten). `zero-shot-tts` flag queued. |
| 38 | `2608.17492` FireRedTTS3 (Xiaohongshu) | moderate (`architectural-novelty`, `engineering-integration`); `flow-matching`, `zero-shot-tts`, `multilingual-tts`, `instruction-conditioned-tts`, `prosody-control` | `autoregressive-codec-tts` off (RedAE trained but never evaluated as a codec; 2026-11-15 rule). Table 1 cells checked; Tables 4-5 rebuilt from the PDF by the agent. Two flags queued (`prosody-control` scope, moderate vs high). |
| 39 | `2608.16053` DuplexGen (Institute of Science Tokyo / Hokkaido University) | moderate (`architectural-novelty`, `dataset-contribution`); `speech-to-speech` only | PDF title "Agentic-DuplexGen" (metadata title kept). Task `[SCA, TTS]` per CrossOracle. Zero-training pipeline confirmed. Flag queued (`spoken-language-model` off; level). |
| 40 | `2608.23791` EmoTra-TTS (LIGHTSPEED / NUS / NTU) | moderate (`architectural-novelty`); `emotion-synthesis`, `autoregressive-codec-tts`, `flow-matching`, `subjective-evaluation` | **Fixed:** added MaskGCT page `2409.00750` to `related_papers` (agent skipped it reading the legacy dedup pointer backwards). Table 2 cells checked. |

- Corpus at **1,155** pages. Q3 (by canonical date): 127 ingested, 261 accepted, 238 rejected.
  Corpus-wide ingest health (`--wiki-dir`): PASS, 0 errors, 1,167 warnings over 1,155 pages.

### Session 2026-11-21: Q3 sweep batch I (#41-#45, one pre-flight rejection)

Pre-flight of the next five by canonical date. VoiceMem `2608.26005` (memory for speech LMs,
speech-in/text-out only) rejected by the user. `2204.07228` (Phonetica): Crossref
`10.1515/phon-2025-0072`, online 2026-08-27 = existing `journal_date`, stays Q3; the De Gruyter PDF
is blocked for scripted download, so the arXiv v2 was ingested with `url_peer_reviewed` and the
italic note (StellarTTS precedent); `source_ids.doi` added. Refill `2608.27360` (Interspeech
template) checked against the full Interspeech 2026 index (1,379 papers): absent, stays preprint.
Actual IDs match the list (5 launches). Agent runtimes: 4, 3, 3, 3 and 2 min.

| # | ID | Result | QC catches and fixes |
|---|---|---|---|
| 41 | `2608.05727` LILAC (Seoul National University) | moderate (`architectural-novelty`); `neural-codec`, `subjective-evaluation` | Supplement MUSHRA table rebuilt from the PDF by the agent. DualCodec linked as `interspeech-2025-0468` (proceedings ID canonical per the BACKLOG pair rule). Cells checked. Level flag queued. |
| 42 | `2608.08638` CuteTTS (Shanghai Innovation Institute / OPPO AI Center / Fudan University) | moderate (`architectural-novelty`); 6 slugs incl. `autoregressive-codec-tts` (own VAE, reconstruction evaluated) | **Fixed:** restored `multilingual` in `conditioning` (agent dropped it with the slug at the 6-slot cap). Cap choice queued (`multilingual-tts`, `speaker-adaptation` dropped). |
| 43 | `2204.07228` FUL representation for multilingual TTS (Newcastle / Oxford / Tencent / Shengrurenxin) | low (`engineering-integration`); `transformer-enc-dec-tts`, `multilingual-tts`, `subjective-evaluation` | Preprint with Phonetica link and note. Prose-vs-table conflict on the page verified (§4.2.2 iMOS 2.45 vs Figure 4 table 3.45). |
| 44 | `2608.24168` FireRedAudio (Xiaohongshu) | moderate (`architectural-novelty`); `spoken-language-model`, `zero-shot-tts`, `instruction-conditioned-tts`, `multilingual-tts`, `flow-matching` | Tables 4 and 7 rebuilt from the PDF by the agent; Table 5 cells checked. FireRedTTS3 `2608.17492` now links it. Level flag queued. |
| 45 | `2608.27360` XTTS as a voice anonymizer (ZHAW) | moderate (`engineering-integration`); `voice-conversion`, `autoregressive-codec-tts` (frozen XTTS GPT, steered), `subjective-evaluation` (9-rater CMOS) | Table 2 rebuilt from the PDF by the agent; averages checked. |

- Corpus at **1,160** pages. Q3 (by canonical date): 132 ingested, 255 accepted, 239 rejected.
  Corpus-wide ingest health (`--wiki-dir`): PASS, 0 errors, 1,167 warnings over 1,160 pages.

### Session 2026-11-21: verification queue and close

All 14 queue items resolved one at a time (see the queue). Page changes: `2608.15910` organization
"Independent Researcher" -> "University of Edinburgh" (from the funding note; new protocol
exception); DuplexGen `2608.16053` moderate -> low. Everything else kept as the agents wrote it.
Session total: 15 pages in three batches (G-I), 5 pre-flight scope rejections (`2608.14029`,
`2608.15369`, `2608.19141`, `2608.19959`, `2608.26005`) and one journal link (`2204.07228`,
Phonetica). Corpus 1,160 pages. Cross-links added
to existing pages: Luna-TTS -> Chatterbox-Flash, FireRedTTS3 -> FireRedAudio.

### Session 2026-11-22: pre-selection of batches J-M (#46-#65) and Q3 sweep batch J (#46-#50)

Pre-selected 20 candidates by canonical date with full pre-flight (user: four batches now), plus
four reserves (`2609.08390` AV-STE, `2609.08936` AuK, `2609.08956` TASTE2, `2609.09263`).
Decisions (user, 2026-11-22, logged in `raw/pipeline_log.md`): APSIPA ASC 2026 (`2609.03363`
PACodec, `2609.07200` KABURI-TTS; APSIPA header on page 1) and ISCSLP 2026 (`2609.03283`)
acceptances stay on arXiv dates in Q3 (proceedings not yet indexed; NCMMSC precedent); AV-STE
`2609.08390` accepted (full-duplex component evaluated on the duplex system's responses).
`2608.27848` was already accepted in the 2026-11-07 triage. `2607.13278` (DAFx) was already
switched to its proceedings PDF on 2026-11-14. None of the 20 is in the Interspeech 2026 index.
Batch J actual IDs match #46-#50 (5 launches). Agent runtimes: 16, 2, 4, 3 and 130 min.

| # | ID | Result | QC catches and fixes |
|---|---|---|---|
| 46 | `2608.03253` CLASVS (BUPT / Li Auto / Tsinghua) | moderate (`architectural-novelty`); `singing`, `flow-matching`, `prosody-control`, `subjective-evaluation` | Table 6 MOS rebuilt by the agent and checked against the PDF. `autoregressive-codec-tts` off (frozen Ming-UniAudio AudioVAE, not evaluated as a codec). Figure checked. |
| 47 | `2608.27848` Is Prosody Lost in Translation? (JHU) | moderate (`empirical-benchmark`); `task: [evaluation]`, `related_concepts` empty | Triage-accepted analysis; EMNLP Findings ingested as preprint. Table 4 checked. Two flags queued (empty slugs; type vs the `2512.16832` precedent). |
| 48 | `2608.28970` LoopTTS (NUS / Tencent / LIGHTSPEED / NTU / CUHK-SZ / SLAI) | moderate (`architectural-novelty`, `dataset-contribution`); 6 slugs incl. `evaluation-metrics` | EMNLP main ingested as preprint. Table 3 checked; figures checked. Cap flag queued (`spoken-language-model` dropped as 7th). |
| 49 | `2606.16417` Joycent (NUS) | moderate (`architectural-novelty`); `diffusion-tts`, `transformer-enc-dec-tts`, `zero-shot-tts`, `disentanglement`, `subjective-evaluation` | v4 retitle noted (metadata title kept); third author added from the v4 PDF. Grad-TTS tagging precedent followed. Tables 5-6 rebuilt by the agent; Table 4 checked. |
| 50 | `2607.19810` SimulS2ST-Omni (CUHK-SZ / Amphion) | moderate (`architectural-novelty`); 6 slugs | Task `[SCA, TTS]` per SimulS2S-LLM. Text-vs-table discrepancy on the page verified (§4.5 "strictly bounded below" vs Table 5 m1 12.96 > 9.47). DualCodec linked as the cited arXiv `2505.13000` (cited-version rule). |

- Corpus at **1,165** pages. Q3 (by canonical date): 137 ingested, 250 accepted, 239 rejected.
  Corpus-wide ingest health (`--wiki-dir`): PASS, 0 errors.

### Session 2026-11-22: Q3 sweep batch K (#51-#55)

Actual IDs match #51-#55 (5 launches). Agent runtimes: 3, 3, 3, 3 and 10 min.

| # | ID | Result | QC catches and fixes |
|---|---|---|---|
| 51 | `2608.30325` HybridEmo (ICT/CAS / UCAS) | moderate (`architectural-novelty`, `evaluation-contribution`); `emotion-synthesis`, `instruction-conditioned-tts`, `rlhf-speech`, `autoregressive-codec-tts`, `subjective-evaluation` | Table 2 cells checked; organization widened to UCAS from page 1. Figure 3 preference shares read from the image by the agent. |
| 52 | `2608.31035` Predictor-based RL study (Spellbrush) | moderate (`empirical-benchmark`, `negative-result`); `rlhf-speech`, `autoregressive-codec-tts`, `subjective-evaluation`, `evaluation-metrics` | Table 1 (dropped by Docling) checked in the PDF. Two flags queued (type; `self-supervised-speech` for WavLM-based reward predictors used in training). |
| 53 | `2608.31037` Codec-token language statistics (Tokyo / Keio / Berkeley) | moderate (`empirical-benchmark`, `evaluation-contribution`); `neural-codec` only | Table IX checked against the PDF. Follows the WER Trap tagging (`task: [codec]`). |
| 54 | `2607.13278` Diffusion music synthesis adapted to VC (AudioLabs Erlangen / Fraunhofer IIS) | moderate (`empirical-benchmark`, `engineering-integration`); 6 slugs incl. `self-supervised-speech` (wav2vec2-XLS-R PPGs) | DAFx proceedings version primary, card `DAFx · 2026 · Conference`, `url_preprint` arXiv. PPG extractor footnote and singer-similarity 3.25 vs 2.75 checked in the PDF. |
| 55 | `2609.01016` Phrase-localized LCG (SNU / University of Seoul) | moderate (`architectural-novelty`, `evaluation-contribution`); `diffusion-tts`, `subjective-evaluation` | **Fixed:** removed `evaluation-metrics` and its concept bullet (region-aware metrics never validated against human judgment; GRAFT rule). `multilingual-tts` off (inference-only on frozen OmniVoice). EMNLP main ingested as preprint. |

- Corpus at **1,170** pages. Q3 (by canonical date): 142 ingested, 245 accepted, 239 rejected.
  Corpus-wide ingest health (`--wiki-dir`): PASS, 0 errors.

### Session 2026-11-22: Q3 sweep batch L (#56-#60)

Actual IDs match #56-#60 (5 launches). The first EntangleCodec run was cut off by the session
limit with nothing written (no page, assets, row or metadata change); retried directly.
Agent runtimes: 3, 3, 34 (retry), 3 and 103 min.

| # | ID | Result | QC catches and fixes |
|---|---|---|---|
| 56 | `2609.01246` Ready to Speak (NAVER LABS Europe) | moderate (`dataset-contribution`, `evaluation-contribution`, `empirical-benchmark`); `evaluation-metrics`, `subjective-evaluation` | EMNLP main ingested as preprint. Heuristic-metric validation against MUSHRA (pooled Spearman +0.84, App. A) checked in the PDF. Pocket TTS left unlinked (no page; product-to-paper rule). |
| 57 | `2609.01723` Membership inference on fine-tuned TTS (UCLA / University of Tennessee, Knoxville) | moderate (`empirical-benchmark`, `evaluation-contribution`); `speaker-adaptation`, `self-supervised-speech` | Org corrected to the page-1 "University of Tennessee, Knoxville". WavLM inside the attack checked. Vocabulary-gap / `speaker-adaptation` flag queued. |
| 58 | `2606.02739` EntangleCodec (Fudan) | moderate (`architectural-novelty`); `neural-codec`, `autoregressive-codec-tts` | Page's correction of the paper's "second on sound" (fourth by Table 1 averages) verified. `spoken-language-model` flag queued. |
| 59 | `2609.03283` MOS prediction: semantics vs acoustics (USTC) | low (`empirical-benchmark`); `evaluation-metrics`, `self-supervised-speech`, `neural-codec` | ISCSLP acceptance kept on arXiv date (user). Tables 2-3 cells checked. |
| 60 | `2609.03363` PACodec (USTC) | moderate (`architectural-novelty`); `neural-codec`, `subjective-evaluation` | **Fixed:** `architecture` `[GAN]` -> `[GAN, VAE]` (quantized-codec convention) on page and index row. APSIPA acceptance kept on arXiv date (user). Table I cells checked. |

- Corpus at **1,175** pages. Q3 (by canonical date): 147 ingested, 240 accepted, 239 rejected.
  Corpus-wide ingest health (`--wiki-dir`): PASS, 0 errors.

### Session 2026-11-22: Q3 sweep batch M (#61-#65)

Actual IDs match #61-#65 (5 launches). Agent runtimes: 4, 3, 6, 21 and 3 min. The 20-paper
pre-selection (batches J-M) is complete; the four reserves remain for the next session.

| # | ID | Result | QC catches and fixes |
|---|---|---|---|
| 61 | `2609.03502` Fixed-voice Thai TTS from synthetic speech (Wayu Research / Paxa Labs / Typhoon) | low (`engineering-integration`, `evaluation-contribution`); `multilingual-tts`, `speaker-adaptation` | Thai + English evaluated (English CER on LibriTTS lines) so `multilingual-tts` holds. Table 6 checked. Level flag queued (automatic-only but bilingual, Sarashina rule). |
| 62 | `2609.03992` Alignment-free Text-Audiobox (Meta) | moderate (`engineering-integration`); `flow-matching`, `zero-shot-tts`, `multilingual-tts`, `emotion-synthesis`, `subjective-evaluation` | Task `[TTS]` on the page (metadata `[TTS, SCA]`; index follows the page). Table 6 checked. Type/level flag queued. |
| 63 | `2605.29948` HoliTok (SJTU / Xiaohongshu) | moderate (`architectural-novelty`); 6 slugs | Docling-lost Table 1 row label resolved by the agent. WavLM distillation in Stage III checked. Cap note queued (`flow-matching`, `multilingual-tts` dropped). |
| 64 | `2607.25351` Voice styles from frozen TTS (Hanyang University, single author) | low (`architectural-novelty`); `speaker-adaptation`, `self-supervised-speech`, `flow-matching` (frozen SupertonicTTS, steered) | Page uses v2 numbers (147 speakers; metadata abstract is v1, 154). Table 1 checked. |
| 65 | `2609.07200` KABURI-TTS (Nagoya / NII / Keio / Waseda) | moderate (`architectural-novelty`); `flow-matching`, `zero-shot-tts`, `subjective-evaluation` | APSIPA kept on arXiv date (user). Table I (merged by Docling) checked against the PDF. Dialogue-synthesis task-tag consistency item queued. |

- Corpus at **1,180** pages. Q3 (by canonical date): 152 ingested, 235 accepted, 239 rejected.
  Corpus-wide ingest health (`--wiki-dir`): PASS, 0 errors.

### Session 2026-11-22: verification queue and close

All 12 queue items resolved one at a time (see the queue). Page changes: `2608.27848` gets
`speech-to-speech` (one-off) and type `[conceptual-contribution]`; `2609.01016` `evaluation-metrics`
restored (one-off); Text-Audiobox `2609.03992` adds `architectural-novelty` and its architecture
figure; HoliTok `2605.29948` swaps `instruction-conditioned-tts` for `flow-matching`; script-to-
dialogue pages ZipVoice-Dialog, DuplexGen and KABURI-TTS retagged `[TTS]` (new protocol rule). A
privacy/security vocabulary gap was added to `BACKLOG.md`. Session total: 20 pages in batches J-M,
no rejections; corpus 1,180 pages.

### Session 2026-11-22: citation-discovery refresh, 2025Q3–2026Q2 (after the ingest close)

User asked to redo the quarterly citation counts up to Q2 2026 and to make citation discovery a
quarter-close step. Rebuilt the citation index, added `scripts/discover/citation_quarterly_top.py`
and reran the per-quarter top 100: 155 candidates, 115 already in the corpus, 40 not (the
2026-06-07 run had missed title-only citations, so WavLM, HuBERT, SoundStream, DAC, VITS and
Voicebox never surfaced). User approved all 40 (24 Tier 1 incl. the SSL models, 16 Tier 2; manual
metadata for the six without arXiv). 34 fetched, 6 hand-built, 36 PDFs downloaded and parsed
(0 failures); PESQ, STOI, VCTK and LJSpeech lack PDFs. Three merge overrides added, index rebuilt.
Procedure documented (protocol section 10, `docs/citation-discovery.md`). The 40 are interleaved
with the Q3 sweep by session; the user picks the stream at session start. Record:
`docs/records/2026-11-22-discovery-quarterly-top100-2025Q3-2026Q2.md`.

### Session 2026-11-24: citation-discovery stream, pre-flight and batch CD-1

**Stream: citation-discovery catch-up** (user choice at session start). Five batches pre-selected,
one tier per batch (user): CD-1 to CD-3 Tier 1 (15 pages), CD-4 and CD-5 Tier 2 (10 stubs), in
canonical date order. No duplicates found (title plus author screen against the whole corpus).
**Peer-reviewed versions (user: Option A, apply the date rule to these not-yet-integrated records
rather than the June arXiv-date precedent).** Venues verified via page 1, Semantic Scholar and
Crossref (DBLP sits behind a bot check). Camera-ready already on arXiv, presented as the
peer-reviewed version (7): VQ-VAE, FastSpeech, DDPM, VITS, ESD (Elsevier OA copy), VAE (ICLR
2014), Transformer. Switched to the free proceedings PDF with `use_peer_reviewed.py` and re-parsed
(7, 0 failures): wav2vec 2.0 (NeurIPS), YourTTS (PMLR), DiT (CVF), LibriTTS-R, Conformer, NISQA,
CAM++ (ISCA). PDF not scriptable (IEEE, OpenReview gate), preprint plus `url_peer_reviewed` (10):
HuBERT, SoundStream, WavLM, Diff-VC, LoRA, FreeVC, PromptTTS, FLEURS, Libri-Light, DNSMOS. The
re-dating moved Transformer (NIPS 2017) into CD-4 and CAM++ out to the next session. Logged in
`raw/pipeline_log.md`. Empty `task: []` is used for SSL and general-ML papers with no task term
(BERT, ECAPA-TDNN precedent).

| Batch | Tier | Papers |
|---|---|---|
| CD-1 | 1 | VQ-VAE `1711.00937`, FastSpeech `1905.09263`, wav2vec 2.0 `2006.11477`, DDPM `2006.11239`, VITS `2106.06103` |
| CD-2 | 1 | HuBERT `2106.07447`, SoundStream `2107.03312`, ESD `2105.14762`, Diff-VC `2109.13821`, WavLM `2110.13900` |
| CD-3 | 1 | YourTTS `2112.02418`, FreeVC `2210.15418`, PromptTTS `2211.12171`, LibriTTS-R `2305.18802`, DiT `2212.09748` |
| CD-4 | 2 | VAE `1312.6114`, LibriSpeech `icassp-2015-librispeech`, MFA `interspeech-2017-1386`, Transformer `1706.03762`, Libri-Light `1912.07875` |
| CD-5 | 2 | Conformer `2005.08100`, DNSMOS `2010.15258`, NISQA `2104.09494`, LoRA `2106.09685`, FLEURS `2205.12446` |

**Batch CD-1.** Actual IDs match the CD-1 row (5 launches). Agent runtimes: 74, 154, 183, 16 and
171 min (long; foreground, not relaunched).

| ID | Result | QC catches and fixes |
|---|---|---|
| `1711.00937` VQ-VAE (NeurIPS 2017) | foundational (`architectural-novelty`); `task: [codec]`, `neural-codec` | Audio results qualitative except the 49.3% phoneme probe (verified §4.3); no `VC` (samples only), no `disentanglement`. Clean. |
| `1905.09263` FastSpeech (NeurIPS 2019) | foundational (`architectural-novelty`); `transformer-enc-dec-tts`, `prosody-control`, `subjective-evaluation` | Tables 1-3 verified (Docling garbled 2-3). `prosody-control` rests on qualitative α-scaling figures, kept to match the FastSpeech 2 page. Clean. |
| `2006.11477` wav2vec 2.0 (NeurIPS 2020, proceedings PDF) | foundational (`architectural-novelty`); `task: []`, `self-supervised-speech` | §5.1 text 5.2/8.6 vs Table 1 4.8/8.2 for 10 min labels verified in the proceedings PDF (p. 5); the page's note stands. Proceedings PDF has no appendices; none cited. Clean. |
| `2006.11239` DDPM (NeurIPS 2020) | foundational (`architectural-novelty`, `conceptual-contribution`); `task: []`, `architecture: [diffusion]`, `diffusion-tts` | Tables 1-2 lost by Docling, rebuilt from the PDF; values verified. Flow Matching page precedent for the architecture-derived slug. Clean. |
| `2106.06103` VITS (ICML 2021, PMLR camera-ready) | foundational (`architectural-novelty`); `[VAE, GAN]`, `gan-vocoder`, `subjective-evaluation` | VCTK CMOS −0.270 (appendix text) vs −0.262 (Table 5) verified on PDF p. 14; page uses the table. Clean. |

- Corpus at **1,185** pages.

**Batch CD-2.** Actual IDs match the CD-2 row (5 launches). Agent runtimes: 14, 4, 3, 13 and 5 min.

| ID | Result | QC catches and fixes |
|---|---|---|
| `2106.07447` HuBERT (arXiv; IEEE TASLP linked) | foundational (`architectural-novelty`); `task: []`, `self-supervised-speech` | No affiliation anywhere in the PDF, so the rule gives "Independent Researcher" (queued). Ablation values verified in the PDF. |
| `2107.03312` SoundStream (arXiv; IEEE TASLP linked) | foundational (`architectural-novelty`); `task: [codec]`, `neural-codec`, `gan-vocoder` (new STFT discriminator), `subjective-evaluation` | **Fixed:** `architecture` `[GAN, VAE]` -> `[GAN]` (not variational; EnCodec page precedent). No affiliation in the PDF ("Independent Researcher", queued). §V-D prose vs Table I ViSQOL mismatch verified. |
| `2105.14762` ESD (Speech Communication, journal OA copy) | high; `task: [VC]`, `voice-conversion`, `emotion-synthesis`, `subjective-evaluation` | **Fixed:** type `[dataset-contribution, conceptual-contribution]` -> `[dataset-contribution]` (the page calls the taxonomy descriptive, not a reframing). Table 5 MCD verified. |
| `2109.13821` Diff-VC (arXiv; ICLR 2022 linked) | high (`architectural-novelty`); `task: [VC]`, `voice-conversion`, `diffusion-tts`, `zero-shot-tts`, `subjective-evaluation` | Docling dropped the tables (agent said clean); values verified in the PDF text. `zero-shot-tts` on unseen-to-unseen one-shot VC. |
| `2110.13900` WavLM (arXiv; IEEE JSTSP linked) | high (`architectural-novelty`); `task: []`, `self-supervised-speech` | Org Microsoft from the page-1 internship footnote (host rule). Table I rebuilt from the PDF; values verified. `review_flags`: level high vs foundational (queued). |

- Corpus at **1,190** pages.

**Batch CD-3.** Actual IDs match the CD-3 row (5 launches). Agent runtimes: 4, 3, 3, 3 and 3 min.

| ID | Result | QC catches and fixes |
|---|---|---|
| `2112.02418` YourTTS (ICML 2022, PMLR proceedings PDF) | high (`architectural-novelty`); `task: [TTS, VC]`, `[VAE, GAN]`; `zero-shot-tts`, `multilingual-tts`, `voice-conversion`, `speaker-adaptation`, `gan-vocoder`, `subjective-evaluation` (6) | arXiv erratum (SCL gradient never propagated) verified in the preprint and stated as preprint-sourced. Table values verified in the PMLR PDF. |
| `2210.15418` FreeVC (arXiv; ICASSP 2023 linked) | high (`architectural-novelty`); `task: [VC]`, `[VAE, GAN]`; `voice-conversion`, `self-supervised-speech`, `zero-shot-tts`, `disentanglement` (SR augmentation ablated), `gan-vocoder`, `subjective-evaluation` | Values verified. `review_flags`: level moderate vs high (queued). |
| `2211.12171` PromptTTS (arXiv; ICASSP 2023 linked) | high (`architectural-novelty`, `dataset-contribution`); `instruction-conditioned-tts`, `transformer-enc-dec-tts`, `prosody-control`, `emotion-synthesis`, `subjective-evaluation` | Prose-vs-Table 6 stage-order swap verified in the PDF. **Fixed:** figure cropped (Docling had included the Table 1 prompt strip). |
| `2305.18802` LibriTTS-R (Interspeech 2023, ISCA PDF) | high (`dataset-contribution`); `task: [TTS]`, `subjective-evaluation` | **Fixed:** "raises MOS for all six speakers" -> five of six (speaker 19: 4.11 to 4.06), flagged by the agent itself, verified on Table 2. `review_flags`: level moderate vs high (queued). |
| `2212.09748` DiT (ICCV 2023, CVF PDF) | foundational (`architectural-novelty`); `task: []`, `[diffusion]`, `diffusion-tts` | Table 2 values verified. E2 TTS not linked (no DiT). `review_flags`: level high vs foundational (queued). |

- Corpus at **1,195** pages.

**Batch CD-4 (Tier 2 stubs, 5 in parallel via the lightweight agent, page only; cleanup sequential).**
Actual IDs match the CD-4 row (5 launches, 1-1.5 min each). All pass the health check. `qc.py`
flags the required `[!info]` Citation Stub banner as disallowed on every stub (false positive: its
callout list is the Tier 1 set). The LibriSpeech agent reported a `[!tip]` it did not write
(self-report wrong, page correct).

| ID | Venue | Org | Notes |
|---|---|---|---|
| `1312.6114` VAE | ICLR 2014 | Universiteit van Amsterdam | No slugs; links VITS, VQ-VAE, YourTTS. |
| `icassp-2015-librispeech` LibriSpeech | ICASSP 2015 | Johns Hopkins University | Links LibriTTS, LibriTTS-R, VALL-E. |
| `interspeech-2017-1386` MFA | Interspeech 2017 | McGill University / University of Maryland | Links FastSpeech 2, ELLA-V, VALL-E R, MegaTTS 3, Diff-VC. |
| `1706.03762` Transformer | NeurIPS 2017 | Google Brain / Google Research / University of Toronto | Table 2 EN-FR 41.8 used (§6.1 prose says 41.0). |
| `1912.07875` Libri-Light | arXiv; ICASSP 2020 linked | Facebook AI / EHESS / ENS / PSL University / CNRS / INRIA | Links wav2vec 2.0, HuBERT, WavLM, AudioLM, VALL-E, SoundStorm. |

- Corpus at **1,200** pages.

**Batch CD-5 (Tier 2 stubs, 5 in parallel, page only).** Actual IDs match the CD-5 row (5
launches, 1-2 min each). All pass the health check (`[!info]` false positive as in CD-4).

| ID | Venue | Org | Notes |
|---|---|---|---|
| `2005.08100` Conformer | Interspeech 2020 (ISCA PDF) | Google | Links Transformer, SoundStorm, Spectron, IndexTTS, HuBERT. |
| `2010.15258` DNSMOS | arXiv; ICASSP 2021 linked | Microsoft | `task: [evaluation]`, `evaluation-metrics` (validated against P.808 MOS; SpeechBrain stub precedent). Table 2 values verified. |
| `2104.09494` NISQA | Interspeech 2021 (ISCA PDF) | Technische Universität Berlin / DFKI | `task: [evaluation]`, `evaluation-metrics` (validated against MOS, Table 4). |
| `2106.09685` LoRA | arXiv; ICLR 2022 linked | Microsoft Corporation | No slugs; links MiniMax-Speech, FillerSpeech, the Africa S2ST page. |
| `2205.12446` FLEURS | arXiv; IEEE SLT 2022 linked | Meta AI Research / Google Research / Carnegie Mellon University | Links T5Gemma-TTS, AudioPaLM, Step-Audio 2, the S2ST benchmark. |

- Corpus at **1,205** pages. All five pre-selected batches done (15 Tier 1, 10 Tier 2).

### Session 2026-11-24: verification queue

All 5 queue items resolved one at a time (see the queue): HuBERT and SoundStream organizations
overridden to Facebook AI and Google (one-off); WavLM raised to foundational; FreeVC, LibriTTS-R
and DiT levels kept; Crossref-derived IEEE journal dates accepted; Diff-VC and LoRA OpenReview links
confirmed by the user in a browser.

### Session 2026-11-25: pre-selection of batches Q3-A to Q3-D and Q3 sweep batch Q3-A

User chose the Q3 sweep and four pre-selected batches of five. Pre-selected the next 20 accepted Q3
records by canonical date (2026-09-08 to 2026-09-11): Q3-A `2609.08390`, `2609.08936`,
`2609.08956`, `2609.09263`, `2609.09677`; Q3-B `2609.09866`, `2609.09903`, `2609.09947`,
`2609.10765`, `2609.11545`; Q3-C `2609.11642`, `2609.11725`, `2607.05276`, `2609.12432`,
`2609.12563`; Q3-D `2609.12728`, `2609.12855`, `2609.12918`, `2609.12945`, `2609.13045`. Reserves
`2609.13792` VoiceMOS 2026, `2609.13909` DiTAR+. Pre-flight: all parsed, no duplicates
(title-match against the whole corpus, authors checked on the near-matches), no scope rejections.
All 20 ingest from arXiv on arXiv dates (EMNLP, SLT, ISCSLP and NCMMSC 2026 under the standing
rules; AACL-IJCNLP 2026 Findings `2609.12563` treated like EMNLP). Pending acceptances get one
closing Field Significance sentence (`2608.23791` precedent). Batch Q3-A actual IDs match the list
(5 launches). Agent runtimes: 3, 29, 110, 3 and 18 min.

| # | ID | Result | QC catches and fixes |
|---|---|---|---|
| 66 | `2609.08390` AV-STE (KAIST) | moderate (`architectural-novelty`); `spoken-language-model`, `speech-to-speech`, `self-supervised-speech` | Table 5 checked against the PDF. Agent flagged the two SCA slugs against my prompt's stricter "adapted LLM" note; the SKILL.md rule covers existing speech LMs fed real audio and measured, so both stay (prompt error, not a queue item). EMNLP 2026 sentence present. |
| 67 | `2609.08936` AuK (Tencent Hunyuan, provisional) | high (`engineering-integration`, `architectural-novelty`); 6 slugs incl. `neural-codec`; `task: [TTS, codec]` | Table 5 Seed-TTS-Eval checked against the PDF. `codec` added for the own AuK-VAE evaluated on reconstruction (`2605.17085` precedent). GAN architecture from the VAE's LSGAN discriminators. Organization and significance queued. |
| 68 | `2609.08956` TASTE2 (MediaTek Research / NTU / NVIDIA) | moderate (`architectural-novelty`, `engineering-integration`); 5 slugs incl. `streaming-tts`, `emotion-synthesis`, `subjective-evaluation` | FD-Bench and Table 5 cells checked against the PDF (three human raters confirmed). TASTE predecessor has no page. `instruction-conditioned-tts` omission queued. |
| 69 | `2609.09263` Voice or Stereotype? (Centific Research / UW) | moderate (`empirical-benchmark`, `evaluation-contribution`); `spoken-language-model`, `speech-to-speech`; `task: [SCA, evaluation]` | Affiliations and Table 2 odds ratios checked against the PDF. No `disentanglement` (title word only). Architecture empty (audit). |
| 70 | `2609.09677` X2-NativeCursor (X Square Robot) | moderate (`architectural-novelty`); `streaming-tts` only | Tables 1-2 checked against the PDF, incl. the ablation's English 0.927 to 10.278. Not linked to sibling X2Streaming-TTS `2608.18661` (not cited). `streaming-tts` for a non-generative tracker queued. |

- Corpus at **1,210** pages. Q3 (by canonical date): 157 ingested, 230 accepted, 239 rejected.
  Corpus-wide ingest health (`--wiki-dir`): PASS, 0 errors.

### Session 2026-11-25: Q3 sweep batch Q3-B (#71-#75)

Actual IDs match the pre-selected list (5 launches). Agent runtimes: 33, 38, 3, 3 and 3 min.

| # | ID | Result | QC catches and fixes |
|---|---|---|---|
| 71 | `2609.09866` UniStream (Tsinghua University) | low (`architectural-novelty`); `neural-codec`, `flow-matching`; `task: [codec]` | Tables 1-2 checked against the PDF. NCMMSC sentence present. `flow-matching` (training-only OT-CFM regularizer, not in `architecture`) and the low level queued. |
| 72 | `2609.09903` SphereVAE (NPU / NetEase) | moderate (`architectural-novelty`); `neural-codec`, `zero-shot-tts`, `diffusion-tts`, `multilingual-tts`; `task: [TTS, codec]` | Affiliations and Tables 1-2 checked against the PDF. `codec` kept (own autoencoder reconstruction, Table 1). Adoption-language QC hit is a false positive ("dominant directions"). |
| 73 | `2609.09947` SpeechAnnotator (NPU / Nanjing University / yutuzhineng / Shenzhen Pimei) | moderate (`engineering-integration`, `dataset-contribution`, `evaluation-contribution`); `spoken-language-model` only | Tables 1-2 checked against the PDF. **Agent wrote the page despite the stop rule** (no TTS trained or evaluated) and claimed the metadata accept cites `2510.03111`; the record has no such note (filter score 0.76). Scope queued. QC hit "Chinese-dominant" is a false positive. |
| 74 | `2609.10765` French full-duplex benchmark (Luqia Technologies) | low (`evaluation-contribution`, `empirical-benchmark`); `spoken-language-model`, `speech-to-speech`; `task: [SCA, evaluation]` | Table 2 row labels (dropped by Docling) rebuilt from the PDF; the page's exception to the paper's "consistently lower latency" (CALLFC interruption 5.300 vs 5.230) verified. EMNLP 2026 (Industry Track) sentence present. Level queued. |
| 75 | `2609.11545` Complex-text robustness for low-resource multilingual TTS (NPU / iFLYTEK) | moderate (`evaluation-contribution`, `empirical-benchmark`); `related_concepts` empty; `task: [TTS, evaluation]` | Prose-vs-table discrepancies (Thai vs Vietnamese highest CER; MMS-TTS vs VoxCPM2 mixed-script) verified against the PDF; page follows the tables without calling them inconsistencies. Empty slugs queued. |

- Corpus at **1,215** pages. Q3 (by canonical date): 162 ingested, 225 accepted, 239 rejected.
  Corpus-wide ingest health (`--wiki-dir`): PASS, 0 errors.

### Session 2026-11-25: Q3 sweep batch Q3-C (#76-#80)

Actual IDs match the pre-selected list (5 launches). Agent runtimes: 166, 9, 6, 3 and 3 min.

| # | ID | Result | QC catches and fixes |
|---|---|---|---|
| 76 | `2609.11642` ZipCodec (Concordia / Mila / Université Laval) | moderate (`architectural-novelty`); `neural-codec`, `self-supervised-speech`, `voice-conversion`, `gan-vocoder`; `task: [codec]` | Table 2 column shift (Docling) rebuilt from the PDF by the agent; values checked. `voice-conversion` follows the FocalCodec family pages (codec evaluated on one-shot VC). |
| 77 | `2609.11725` NCDE acoustic model (University of Sheffield) | moderate (`architectural-novelty`); `transformer-enc-dec-tts`, `emotion-synthesis`, `subjective-evaluation` | Tables II-III checked against the PDF. Architecture tags describe the StyleTTS 2 host; no controlled term for neural CDEs (vocabulary gap queued). IEEE SLT 2026 sentence present. |
| 78 | `2607.05276` ProPS (JHU / AMIAD / UC3M) | low (`architectural-novelty`); `instruction-conditioned-tts` only | Table I checked against the PDF. Canonical date 2026-09-11 (v2). Agent wrote the page and flagged scope itself: it generates x-vector distributions from text descriptions, no speech synthesized. Scope queued. |
| 79 | `2609.12432` VoxTubeS (NII / USTC) | moderate (`dataset-contribution`, `empirical-benchmark`); `voice-conversion`, `gan-vocoder`, `self-supervised-speech`, `flow-matching`; page `task: [VC, TTS]` | Table II and the gender-FDR text-vs-table point (OHNN 0.987/0.986 vs DAIEN(−1.0) 0.998) verified against the PDF. `TTS` added on the page for the DAIEN-TTS family (metadata `task` stays as fetched). `architectural-novelty` omission queued. |
| 80 | `2609.12563` TokenMapper (Ben-Gurion University of the Negev) | moderate (`architectural-novelty`); `neural-codec`, `subjective-evaluation` | Headline ranges (WER 5.85-9.98, MOS 2.29-4.39, latency -4.8 to -94.5%) checked against the PDF. AACL-IJCNLP 2026 (Findings) sentence present. FunCodec and X-Codec kept as unlinked accepted IDs. |

- Corpus at **1,220** pages. Q3 (by canonical date): 167 ingested, 220 accepted, 239 rejected.
  Corpus-wide ingest health (`--wiki-dir`): PASS, 0 errors.

### Session 2026-11-25: Q3 sweep batch Q3-D (#81-#85)

Actual IDs match the pre-selected list (5 launches). Agent runtimes: 66, 19, 11, 13 and 3 min.

| # | ID | Result | QC catches and fixes |
|---|---|---|---|
| 81 | `2609.12728` X-Pred MeanFlow (NPU / Shenzhen Pimei) | moderate (`architectural-novelty`); `flow-matching`, `streaming-tts` | Tables 1-2 checked against the PDF. ISCSLP 2026 sentence present. B-CMOS undefined in the paper, so no `subjective-evaluation`. |
| 82 | `2609.12855` AlignDPO (ConnexAI) | moderate (`architectural-novelty`); `rlhf-speech`, `autoregressive-codec-tts`, `zero-shot-tts`, `subjective-evaluation` | Tables 1 and 3 and the 15-listener A/B test checked against the PDF. IEEE SLT 2026 sentence present. |
| 83 | `2609.12918` PhaseGAN (Inner Mongolia University) | moderate (`architectural-novelty`); `gan-vocoder`, `subjective-evaluation` | Table 1 and the 20-listener MOS checked against the PDF. Novelty note on Vocos also learning phase without a phase loss is consistent with the Vocos page `2306.00814`. |
| 84 | `2609.12945` StepAudio 3 Gen (StepFun) | moderate (`architectural-novelty`); 5 slugs; page `task: [TTS]` (`singing` dropped: no singing evaluation) | **Fixed:** removed `neural-codec` and its bullet (the page itself says the tokenizer has no reconstruction metrics; evaluated-evidence rule). Table 4 and Elo checked against the PDF. Organization from the page-1 author line "StepFun-Audio Team". Metadata `task` stays as fetched. `spoken-language-model` queued. |
| 85 | `2609.13045` Kraken (Sony Group / Sony Europe) | moderate (`engineering-integration`, `empirical-benchmark`); `speech-to-speech`, `spoken-language-model`, `self-supervised-speech`, `gan-vocoder`, `subjective-evaluation` | Tables 3, 5 and 6 checked against the PDF. No `codec` (tokenizer reconstruction not evaluated). Type queued. |

- Corpus at **1,225** pages. Q3 (by canonical date): 172 ingested, 215 accepted, 239 rejected.
  Corpus-wide ingest health (`--wiki-dir`): PASS, 0 errors.

### Session 2026-11-25: verification queue

All 13 queue items resolved one at a time (see the queue). Changes: AuK organization set to
"Tencent Hunyuan / Shanghai Jiao Tong University / Shanghai Innovation Institute" from the page-1
header logos (user; image-only, missed by text extraction); UniStream `flow-matching` dropped;
complex-text robustness `2609.11545` gained `multilingual-tts` (False Resonance carve-out); NCDE
architecture gap added to `BACKLOG.md`. Kept as written: AuK high, TASTE2 without
`instruction-conditioned-tts`, X2-NativeCursor `streaming-tts`, SpeechAnnotator and ProPS in scope,
French benchmark low, VoxTubeS without `architectural-novelty`, StepAudio 3 Gen
`spoken-language-model`, Kraken type.

### Session 2026-11-26: pre-selection of batches Q3-b32 to Q3-b35 and Q3 sweep batch Q3-b32

User chose the Q3 sweep and four pre-selected batches of five. **Batch labels changed (user,
2026-11-26):** `Q{quarter}-b{n}` with `n` counting across the whole quarter's sweep (31 batches so
far: 1-14, A-M, Q3-A to Q3-D), so this session runs Q3-b32 to Q3-b35; rule in protocol section 3.
Pre-selected the next accepted Q3 records by canonical date (2026-09-12 to 2026-09-17): Q3-b32
`2609.13792`, `2609.13909`, `2606.13989`, `2609.14231`, `2609.14740`; Q3-b33 `2609.14817`,
`2606.10581`, `2609.15184`, `2609.15313`, `2609.15759`; Q3-b34 `2606.31105`, `2606.31247`,
`2609.13413`, `2609.16514`, `2609.16614`; Q3-b35 `2609.16989`, `2609.17509`, `2608.25218`,
`2609.20124` (reserve, replacing #104), `2609.18856`. Pre-flight: all parsed, no duplicates (title
match against the whole corpus, author overlap on near-matches; `2609.15313` vs rejected TS-OPD
`2609.29464` is a different paper), no scope rejections, page-1 notices read with `pypdfium2`.
Venue handling: **COLM 2026 `2609.18677` Voice of Reason re-dated to Q4** (user verified it in the
COLM accepted-paper list; conference start 2026-10-06; `conference_date`, `peer_reviewed_venue`
COLM, date rule re-applied 09-16 -> 10-06; preprint kept as source; `review | re-dated` line in
`raw/pipeline_log.md`), reserve `2609.20124` moved in as #104. SLT 2026 (`2606.13989` page-1
notice, `2609.17509`, `2608.25218` camera-ready v2), ISCSLP 2026 (`2609.14740`) and EMNLP 2026
(`2606.10581` page-1 notice) get the preprint card plus the closing Field Significance sentence;
CVSS-X `2609.13413` (non-archival SALMA workshop at EMNLP) gets a variant naming the workshop as
non-archival. The AAAI 2027 copyright line on `2609.14817` page 1 is the submission template, not
an acceptance (plain preprint). Batch Q3-b32 actual IDs match the list (5 launches). Agent
runtimes: 3, 2.5, 9, 3 and 3 min.

| # | ID | Result | QC catches and fixes |
|---|---|---|---|
| 86 | `2609.13792` VoiceMOS Challenge 2026 (Nagoya / SJTU / TU Braunschweig / CUHK-SZ / Edinburgh / NICT) | moderate (`empirical-benchmark`, `evaluation-contribution`); `evaluation-metrics`, `subjective-evaluation`; `task: [evaluation, TTS]` | Top scores (0.779 T09 ACR, 0.487 T01 CCR, 0.785/0.758 T02) checked against §4. SRCC metric naming matches UrgentMOS (agent's vocabulary flag needs no action). Author-name order queued. |
| 87 | `2609.13909` DiTAR+ (NPU) | moderate (`architectural-novelty`); `diffusion-tts`, `zero-shot-tts`, `multilingual-tts`, `subjective-evaluation` | Tables 1-2 and the 10 professional raters checked. Q-MOS below DiTAR (3.82 vs 3.88) stated on the page. Follow-up to DiTAR `2502.03930`, linked. |
| 88 | `2606.13989` Mask, Sample, Revise (UFG / UFMT / Elsa Speak) | moderate (`architectural-novelty`, new inference procedure); `flow-matching`, `zero-shot-tts`, `subjective-evaluation` | Table I and the 19-listener MOS checked. SLT 2026 sentence present. Page states that all external systems beat it. |
| 89 | `2609.14231` NVV-aware DiTAR, NVVSpeech Challenge Track 2 (Tencent HY Speech Team) | moderate (`engineering-integration`); `diffusion-tts`, `multilingual-tts`, `subjective-evaluation` | Table 5 rebuilt from the PDF (Docling dropped row labels): LALM 72.94 vs baseline 73.96, subjective 2.997 vs 2.893, final 62.786 vs 61.431. The Table 4 vs Table 1 single-sample mismatch stated on the page is verified in the PDF. Undescribed raters queued. |
| 90 | `2609.14740` CoT-TTS Challenge system (NPU / Shenzhen Pimei / Nanjing University) | low (`engineering-integration`); `autoregressive-codec-tts`, `instruction-conditioned-tts`, `rlhf-speech`, `multilingual-tts`, `subjective-evaluation` | ISCSLP sentence present. LLM-judge scores kept out of `evaluation-metrics`. Two text-vs-Table-1 overstatements stated as table facts. Undescribed raters and the unnamed tokenizer queued. FlexiVoice linked at its ICLR canonical ID. |

- Corpus at **1,230** pages. Corpus-wide ingest health (`--wiki-dir`): PASS, 0 errors.

### Session 2026-11-26: Q3 sweep batch Q3-b33 (#91-#95)

Actual IDs match the pre-selected list (5 launches). Agent runtimes: 3, 7, 38, 164 and 2 min.

| # | ID | Result | QC catches and fixes |
|---|---|---|---|
| 91 | `2609.14817` Tone on a Budget, DunDun metric (Landmark University / FUNAAB) | moderate (`evaluation-contribution`); `evaluation-metrics` only; `task: [evaluation, TTS]` | Listener-study numbers (89.6% over 67 trials, 15 of 19 pairs, p = 0.019, AUROC 0.612) checked against the PDF. Third author "Independent Researcher" left out of the org join. `evaluation-metrics` queued. |
| 92 | `2606.10581` ParaBridge (CUHK-SZ / Tencent Hunyuan / Shenzhen Loop Area Institute / Amphion / Tsinghua) | moderate (`architectural-novelty`); `spoken-language-model` only | In scope by precedent (speech-LM dialogue behaviour judged on responses: VoxSafeBench `2604.14548`, Self-EmoQ, VoiceBench). EMNLP sentence present. No `rlhf-speech` (distillation, no reward). Tables 1 and 3 (split by Docling into three) checked. Type queued. |
| 93 | `2609.15184` Cross-Lingual F5-TTS 2 (JHU / SJTU / SII / Geely / Zhejiang / Fudan) | moderate (`architectural-novelty`); `flow-matching`, `zero-shot-tts`, `multilingual-tts`, `subjective-evaluation` | Affiliations from the page-1 footnotes; Tables II-VII checked (VI-VII merged rows rebuilt from the PDF). Successor to `2509.14579`, linked; F5-TTS at `2025.acl-long.313`. Type follows the LLM-Codec rule (agent flag, not queued). |
| 94 | `2609.15313` JO-OPD (Huawei / CUHK / CityU) | moderate (`architectural-novelty`); `spoken-language-model`, `speech-to-speech` | Spoken answers transcribed with Whisper and scored (§4), so `speech-to-speech` holds. Tables 1, 2 and 4 checked. Page states Response-SFT beats JO-OPD on Step-Audio 2 GSM8K spoken answers (39.80 vs 35.25). |
| 95 | `2609.15759` Streaming user transcription in full-duplex S2S (NVIDIA) | moderate (`engineering-integration`); `spoken-language-model`, `speech-to-speech` | Accepted in triage (agent told not to stop). Turn-taking, barge-in, Full-Duplex-Bench and VoiceBench evaluated. WER values checked. SALMONN-omni arXiv `2411.18138` correctly not linked to the NeurIPS page (different paper). |

- Corpus at **1,235** pages. Corpus-wide ingest health (`--wiki-dir`): PASS, 0 errors.

### Session 2026-11-26: Q3 sweep batch Q3-b34 (#96-#100)

Actual IDs match the pre-selected list (5 launches). Agent runtimes: 2.5, 4, 2, 3 and 3 min.

| # | ID | Result | QC catches and fixes |
|---|---|---|---|
| 96 | `2606.31105` Attacking UTMOS (Nagoya University) | moderate (`evaluation-contribution`, `negative-result`); `evaluation-metrics`, `subjective-evaluation`; `task: [evaluation]` | Δqp table (§IV-D) and the 14-listener test checked. `evaluation-metrics` under the protocol rule that a paper evaluating how a concept is measured earns it (False Resonance). No `neural-codec`/`gan-vocoder` (attack input spaces only). |
| 97 | `2606.31247` FlexiSLM (CUHK-SZ / ByteDance) | moderate (`architectural-novelty`, `engineering-integration`); `spoken-language-model`, `speech-to-speech`, `autoregressive-codec-tts`, `neural-codec`, `subjective-evaluation`; page `task: [SCA, TTS]` | Table 3 merged rows rebuilt from the PDF; Tables 3, 16 and 17 checked. `TTS` added on the page for the evaluated TTS output (metadata `task` stays as fetched). FlexiCodec linked at `2510.00981` (the ICLR record is a legacy pointer). Combined type has 82 corpus precedents. |
| 98 | `2609.13413` CVSS-X (UFG / UFMT / UNESP) | moderate (`dataset-contribution`); `speech-to-speech` only | SALMA non-archival sentence present. Tables 4-5 checked. No `multilingual-tts` (off-the-shelf OmniVoice generation). Slug queued. |
| 99 | `2609.16514` The Evolving Bottleneck, CosyVoice retrospective (Alibaba Token Foundry) | moderate (`conceptual-contribution`); `flow-matching` only | No original experiments; every number labelled as restated (Table 1, checked). Linked to the four lineage pages. Docling misread "= 0" for the PDF's "≠ 0" caught by the agent. MaskGCT `2409.00750` link is a legacy pointer (correct). Slug queued. |
| 100 | `2609.16614` RoleBreak (HKU / Kami AI) | moderate (`evaluation-contribution`, `empirical-benchmark`); `spoken-language-model`, `speech-to-speech`; `task: [SCA, evaluation]` | Table 2 checked. Spoken output scored with UTMOSv2 and emotion2vec+. No `evaluation-metrics`: the DeepSeek judge (94.55% human agreement) is an existing LLM scorer of response content (agent flag, resolved by the reused-scorer rule, not queued). |

- Corpus at **1,240** pages. Corpus-wide ingest health (`--wiki-dir`): PASS, 0 errors.

### Session 2026-11-26: Q3 sweep batch Q3-b35 (#101-#105)

Actual IDs match the pre-selected list with the reserve at #104 (5 launches). Agent runtimes: 7,
26, 2.5, 3 and 32 min.

| # | ID | Result | QC catches and fixes |
|---|---|---|---|
| 101 | `2609.16989` Taming Long-form TTS, LACI (Argmax / University of Virginia / Bilkent) | moderate (`architectural-novelty`, `evaluation-contribution`); `autoregressive-codec-tts`, `zero-shot-tts` | Table 2 checked; the page already says LACI ties the baseline under 500 words (the agent's suggested fix was not needed). No `evaluation-metrics` for wSIM (authors' own inspection only). |
| 102 | `2609.17509` LACE (Carnegie Mellon University) | moderate (`architectural-novelty`); `neural-codec`, `autoregressive-codec-tts`, `subjective-evaluation`; `task: [codec, TTS]` | SLT sentence present. Table II rebuilt from the PDF; Tables I-II and the 35-rater MOS checked. |
| 103 | `2608.25218` TurnBench (Sesame AI / Mundo AI / CMU / NTU / Academia Sinica / Oto / Brno UT) | moderate (`dataset-contribution`, `evaluation-contribution`, `empirical-benchmark`); `spoken-language-model` only; `task: [SCA, evaluation]` | SLT sentence present. Table IV checked against the PDF (VAP 0.845, Gemini 0.657 at 0.022 FPR, 1234 ms); the paper's loose "Gemini lowest FPR" not repeated (Semantic VAD 0.018). |
| 104 | `2609.20124` Live-ProsodyJudge (CUHK-SZ / Taobao & Tmall Group of Alibaba) | moderate (`evaluation-contribution`, `architectural-novelty`); `evaluation-metrics`, `subjective-evaluation`, `spoken-language-model`; `task: [evaluation, TTS]` | Reserve. Tables 2 and 5 checked. Validated on 1,043 human-labelled TTS pairs. No `rlhf-speech` (GRPO trains the judge; TTS post-training is future work). |
| 105 | `2609.18856` GrainSpeech (Delft University of Technology) | moderate (`architectural-novelty`); `transformer-enc-dec-tts` only | Table 1 and §3.3 checked. `transformer-enc-dec` for an attention-free FastSpeech-style model per the vocabulary definition (no efficiency slug exists). No human raters (stated by the paper). Matcha-TTS kept as an unlinked accepted ID. |

- Corpus at **1,245** pages. Q3 (by canonical date): 192 ingested, 194 accepted, 239 rejected.
  Corpus-wide ingest health (`--wiki-dir`): PASS, 0 errors. Session-close sweep: all 20 listed IDs
  `ingested`; `2609.18677` stays `accepted` (Q4).

### Session 2026-11-26: verification queue

All 7 queue items resolved one at a time (see the queue); every item kept as written, no page
edits. The user asked whether a dataset/benchmark tag exists: only `field_significance.type`
(`dataset-contribution`, 247 pages; `empirical-benchmark`/`evaluation-contribution`, 446) and
`task: evaluation`, no concept; a generated datasets/benchmarks catalogue page was added to
`BACKLOG.md` (P2).

### Session 2026-11-27: citation-discovery stream, venue pass and batch CD-6

**Stream: citation-discovery catch-up** (user choice at session start). The 11 parsed records
remaining from the 2025Q3–2026Q2 refresh were venue-checked one at a time in chat (Option A,
protocol section 2; page 1, arXiv comment and Crossref; Semantic Scholar rate-limited all session,
DBLP behind its bot check). Camera-ready already on arXiv (1): DAC (NeurIPS 2023). Switched to the
free proceedings PDF and re-parsed (2, 0 failures): Voicebox (NeurIPS 2023), SyncLLM (EMNLP 2024,
ACL Anthology). PDF not scriptable, preprint plus `peer_reviewed_venue` and `url_peer_reviewed`
(6): Matcha-TTS and FunCodec (ICASSP 2024), UTMOSv2 (SLT 2024), SemantiCodec (IEEE JSTSP, Crossref
creation date), Stable Audio Open (ICASSP 2025, the corpus's first ICASSP 2025 date, 2025-04-06),
X-Codec (AAAI 2025). Matcha-TTS: arXiv v2 says "Final version" but page 1 has no venue line; the
user chose to keep it as the preprint (option 2). FunCodec's arXiv comment says only "submitted";
Crossref confirms the ICASSP 2024 paper. **X-Codec: the AAAI OJS PDF is free but behind an Anubis
bot check** (not worked around); the user could not download it this session, so the preprint is
kept with AAAI as the peer-reviewed venue; a later switch stays possible before ingest (same date,
re-parse only). Qwen3-ASR is a technical report: no change. CAM++ was switched on 2026-11-24.
Logged in `raw/pipeline_log.md` (2026-11-27). Re-sorted by the new dates into CD-6 to CD-8
(CD-6 and CD-7 four Tier 1 papers each, so a batch summary falls after every 4).

| Batch | Tier | Papers |
|---|---|---|
| CD-6 | 1 | DAC `2306.06546`, Voicebox `2306.15687`, Matcha-TTS `2309.03199`, FunCodec `2309.07405` |
| CD-7 | 1 | SyncLLM `2409.15594`, SemantiCodec `2405.00233`, UTMOSv2 `2409.09305`, X-Codec `2408.17175` |
| CD-8 | 2 | CAM++ `2303.00332`, Stable Audio Open `2407.14358`, Qwen3-ASR `2601.21337` |

**Batch CD-6.** Actual IDs match the CD-6 row (4 launches). Agent runtimes: 4, 4, 3 and 38 min.

| ID | Result | QC catches and fixes |
|---|---|---|
| `2306.06546` DAC (NeurIPS 2023, arXiv camera-ready) | high (`architectural-novelty`, `engineering-integration`); `neural-codec`, `gan-vocoder`, `subjective-evaluation` | Tables 2-4 garbled by Docling, rebuilt from the PDF; all cells verified. `gan-vocoder` earned under the 2026-10-24 rule (DAC's own multi-band STFT discriminator, ablated); the rule's "inherited from DAC" exclusion is for later reusers. MUSHRA plot-only, "not reported". Clean. |
| `2306.15687` Voicebox (NeurIPS 2023, proceedings parse) | foundational (`architectural-novelty`, `evaluation-contribution`); `flow-matching`, `zero-shot-tts`, `multilingual-tts`, `subjective-evaluation` | Tables 2-8 and B3 verified against the camera-ready (all 36 cross-lingual cells). Fixed by hand: em dash after "Foundational" in the callout; "reproducible metric set" (no code or weights released). Metadata `authors` lacks Wei-Ning Hsu; the page uses `authors_full`. |
| `2309.03199` Matcha-TTS (preprint, ICASSP 2024 note) | high (`architectural-novelty`); `flow-matching`, `transformer-enc-dec-tts`, `subjective-evaluation` | Agent could not locate Table 1 in the PDF; read from page 4 by hand, all cells verified, plus the t-test pairs. Fixed by hand: the abstract card claimed higher naturalness than VITS "with as few as 2 to 10 steps" (MAT-2 3.65 vs VITS 3.71; MAT-2/MAT-4 vs VITS not significant); now highest MOS at 10 steps, lowest WER at 2-10, lowest training memory. |
| `2309.07405` FunCodec (preprint, ICASSP 2024 note) | moderate (`engineering-integration`, `architectural-novelty`); `neural-codec` | Tables 1 and 6 rebuilt from the PDF; Tables 3-6 verified. Two documented disagreements with the authors (residual combiner wins only at 100 tokens/s; FreqCodec not ahead at 100). Org "Alibaba Group (DAMO Academy)". The paper gives DAC the AudioPaLM arXiv ID; mapped to `2306.06546` (AudioPaLM also genuinely cited). Clean. |

- Corpus at **1,249** pages.

### Session 2026-11-27: batch CD-7, first two papers (user: one more after SyncLLM)

**Batch CD-7 (partial).** Actual IDs match CD-7 rows 1-2. Agent runtimes: 36 and 14 min.

| ID | Result | QC catches and fixes |
|---|---|---|
| `2409.15594` SyncLLM (EMNLP 2024, proceedings parse) | high (`architectural-novelty`); task SCA; `spoken-language-model`, `speech-to-speech`, `self-supervised-speech` (HuBERT units), `subjective-evaluation` (32 raters) | Tables 2-7 verified against the proceedings PDF. **The agent's permission check denied reading other paper pages**, so its three later-paper Wiki Connections bullets were generic; rewritten by hand from the eight pages that mention SyncLLM (AV-Dialog, the full-duplex survey, SALM-Duplex; BayLing-Duplex dropped, related-work mention only). |
| `2405.00233` SemantiCodec (preprint, IEEE JSTSP note) | high (`architectural-novelty`); `neural-codec`, `diffusion-tts`, `subjective-evaluation` | Later-paper mentions gathered by the main session and passed in the prompt (new practice, worked). Tables II and III rebuilt from the PDF; matched-pair comparisons verified across all 11 columns. `diffusion-tts` by the architecture-derived-slug rule (own latent-diffusion decoder). `self-supervised-speech` removed at the queue (AudioMAE). |

- Corpus at **1,251** pages. CD-7 rows 3-4 (UTMOSv2, X-Codec) and CD-8 remain.

### Session 2026-11-27: verification queue

All 3 queue items resolved one at a time (see the queue): DAC and Matcha-TTS kept at high;
`self-supervised-speech` removed from SemantiCodec (AudioMAE is a general-audio SSL encoder, not a
speech model; ALMTokenizer earns the slug through wav2vec 2.0). Slug and concept bullet removed,
health check passes.

### Session 2026-11-28: citation-discovery sources completed (no pages)

All 40 citation-discovery records now have a parsed source; no pages were written. **Datasets
without a paper (user):** VCTK and LJSpeech are Tier 2 stubs built from their dataset pages, since
they have no experiments to make claims about and stay out of integration. VCTK moved from Tier 1
(its 2026-11-22 tier came from the title-keyword SR flag, "Voice Cloning"). Source text written as
`raw/parsed/{id}/paper.md` with a source note: VCTK from the Edinburgh DataShare item record (REST
API) and README.txt, LJSpeech from keithito.com; `pdf_source: dataset-page`. LJSpeech's
`published_date` stays the 2017-01-01 placeholder (the page gives no release date). **PESQ and
STOI (links from the user):** STOI from the first author's site (the ICASSP 2010 proceedings
version, IEEE footer on page 1), PESQ from a third-party copy in author format (recursosvoip.com;
title and authors match); `pdf_source: author`, venue ICASSP with the DOI as `url`; both parsed
(18 and 14 references). **New field `url_author_copy` (user):** a free copy hosted by an author or
their institution, never a third-party mirror, shown on the card as `[→ Author copy]` (schema and
both skill templates). Set for STOI (encoded URL, parentheses break Markdown links) and backfilled
on LibriSpeech (Daniel Povey's copy; page, card and `wiki/log.md` misc line); PESQ left without it.
**X-Codec:** the user saved the AAAI OJS PDF from a browser; page 1 verified (AAAI-25 line), interim
`peer_reviewed_venue` fields cleared, switched with `use_peer_reviewed.py` and re-parsed (53
references; the AAAI heading-less bibliography issue did not occur). **Site deploy:** the
2026-11-27 bump's deploy failed with "Multiple artifacts named github-pages"; cause: re-running the
same workflow run after a first-attempt deploy failure uploads a second artifact. A local
`npx quartz build` of content 07ecdf3 passed (1,307 files, 211 MB). The user started a fresh run;
an optional per-attempt artifact name in `deploy.yml` was offered, not applied.

| Batch | Tier | Papers |
|---|---|---|
| CD-7 (rows 3-4) | 1 | UTMOSv2 `2409.09305`, X-Codec `2408.17175` (AAAI proceedings parse) |
| CD-8 | 2 | CAM++ `2303.00332`, Stable Audio Open `2407.14358`, Qwen3-ASR `2601.21337`, PESQ `icassp-2001-pesq`, STOI `icassp-2010-stoi` |
| CD-9 | 2 | VCTK `cstr-vctk-2019`, LJSpeech `keithito-ljspeech-2017` (dataset-page sources) |

---

### Session 2026-11-29: Q2 2026 quarter-close venue check (no new pages)

First run of the new quarter-close venue check (`docs/ingest-protocol.md` §10 step 3, added
2026-11-28 after the Q2 integration stream's local handoff note listed 21 Q2 records with
provisional preprint dates). Candidates: the audit script's unfrozen Q2 entries unioned with an
`arxiv_comment` scan and proceedings duplicates: 71 flagged, 40 already resolved by earlier
migrations, 31 settled. Overrides and per-record evidence:
`docs/records/2026-11-29-q2-venue-check.yaml`; applied with `migrate_peer_reviewed_versions.py`
(log lines moved into the 2026-11-29 sections).

- **Q2 to Q3 (13):** 5 ACL (Anthology cache, exact title and first three authors), 6 ICML (the
  OpenReview duplicates already in the corpus), 2 ICPR (Springer LNCS published-online dates).
- **Venue added, stays Q2 (14):** 5 ICASSP, 2 CVPR (Crossref; CVF open access), ICMR, Speech
  Prosody, DialRes (LREC workshop), 3 IEEE TASLP, IEEE TBME. The user confirmed the Xplore dates for
  `2605.25669` (2026-05-27) and `2605.26812` (2026-05-19).
- **User exception:** `2603.24116` appeared in IEEE Access in 2025, which the date rule would move
  to 2025Q4 (already integrated). The user kept it in Q2: venue and link recorded, no
  `journal_date`. The metadata health check warns `peer_reviewed_date_present` on it; expected.
  Once Q2 integration freezes it, `journal_date` can be added.
- **Not accepted (7):** `2605.16026` (the ACL acceptance is S2ST-Omni's), `2606.24714`,
  `2606.26618` (template wording), `2607.01238` (not in the Interspeech 2026 index), `2604.12383`,
  `2604.22225`, `2605.30792` (submitted). Recorded as `deferred` in the overrides file so they are not
  re-raised.
- The integration handoff named 14 Q3 moves; 13 confirmed (`2605.16026` was a false positive) and
  `2606.24714` stays a preprint. The check also found 12 records the handoff missed (CVPR, ICMR,
  DialRes, journals, `2603.24116`).

Counts: Q2 162 ingested (was 175), Q3 204 ingested (was 191). Health: metadata and ingest modules
pass with 0 errors. For Q2 integration: regenerate the manifest; the venue check is resolved.

### Session 2026-11-29: citation discovery CD-7 to CD-9, catch-up complete (9 pages)

Citation-discovery catch-up finished: **40 of 40** records from the 2025Q3–2026Q2 refresh ingested.
Limits checked first with `scripts/check_limits.py` (5-hour 11%, weekly 1%).

- **CD-7 (Tier 1, one at a time, cleanup, QC and PDF spot-check after each):** UTMOSv2
  `2409.09305` (preprint card, SLT 2024 link and note; tags `evaluation-metrics`,
  `self-supervised-speech`; all Key Results numbers checked against Tables 2, 3 and 4a-4d) and
  X-Codec `2408.17175` (AAAI 2025 proceedings parse, no italic note; tags `neural-codec`,
  `autoregressive-codec-tts`, `zero-shot-tts`, `self-supervised-speech`; Table 1 and 2 checked).
  Agent runtimes 38 and 12 minutes.
- **CD-8 (Tier 2, 5 in parallel, page only):** CAM++ `2303.00332`, Stable Audio Open `2407.14358`,
  Qwen3-ASR `2601.21337`, PESQ `icassp-2001-pesq` and STOI `icassp-2010-stoi` (card
  `[→ Author copy]`). PESQ and STOI get `evaluation-metrics` (validated against listening tests);
  the others no concept slug. The PESQ agent's corpus-wide grep was blocked by its permission
  check, so it links only the codec-metrics study.
- **CD-9 (Tier 2, 2 in parallel):** VCTK `cstr-vctk-2019` (University of Edinburgh) and LJ Speech
  `keithito-ljspeech-2017` (Independent Researcher: no institution on the page), from their dataset
  pages; no metrics or claims. Card header `Dataset · {year} · Dataset Release` (no precedent for
  `venue: other`); frontmatter keeps `venue: other`.
- **Queue (user):** UTMOSv2 kept high, type changed to [engineering-integration,
  evaluation-contribution]; X-Codec kept high, type unchanged.

Counts: 1,260 pages; 1,268 ingested, 217 accepted (194 Q3, 23 Q4). Health: metadata and ingest
modules pass with 0 errors, warnings unchanged (13 and 1,167).

### Session 2026-11-29 (evening): pre-flight of 25 and Q3 sweep batches Q3-b36 to Q3-b39 (20 pages)

User chose the Q3 sweep and **25 papers in five batches of 5** (Q3-b36 to Q3-b40, #106-#130;
2026-09-18 to 2026-09-24). Pre-flight: all accepted and parsed, no duplicates (title match against
the whole corpus; same-group pairs checked by full author names and abstracts: Interactive TTS vs
Script-to-Drama `2609.33362`, Qwen-Audio-3.1 vs Fun-Audio-Chat, StreamTN vs SpeechAnnotator, ECAPA
vs Fast-VGAN, all different papers), page-1 notices read with `pypdfium2`, no scope rejections.
Venues: ECCV 2026 ABAW workshop (`2609.21683`, not in Crossref) and SLT 2026 (`2609.24267`,
`2609.27372`, `2609.27378`) got the pending-acceptance sentence; SPECOM `2607.05250` used the
StellarTTS layout (already dated 2026-09-19); "submitted to ICASSP 2027" and a bare IEEE copyright
notice (`2609.30416`) are not acceptances. **Missed at pre-flight:** `2609.25379` carries the DCASE
2026 workshop running header (28-29 October 2026) with no acceptance statement or arXiv comment;
treated as the template (AAAI precedent), plain preprint. Standing block rebuilt from protocol
section 4 (`q3_base_1129.md`, infra 8c664d2). Limits checked between papers
(`scripts/check_limits.py`): the 5-hour window reached 84% during Q3-b37, the user chose to
continue, and it reset mid-batch. Batch IDs match the list in every batch (20 launches). Agent
runtimes 2-17 min, outliers 50 min (`2609.04455`) and 12.5 min (`2609.27399`).

| # | ID | Result | QC catches and fixes |
|---|---|---|---|
| 106 | `2609.19334` tool calls in full-duplex models (NVIDIA) | moderate (`engineering-integration`); `spoken-language-model`, `speech-to-speech` | Tables 1-7 verified; Docling lost Tables 5-6, rebuilt from the PDF. Evaluations score agent text, stated in a warning. |
| 107 | `2609.21683` ReACT-TTS (Sogang University) | low (`architectural-novelty`); `diffusion-tts`, `emotion-synthesis`, `subjective-evaluation`; task trimmed to TTS | ABAW sentence. Planning gains have CIs including zero; synthesized WER about 1.0; both stated. Queue: `emotion-synthesis` kept (user). |
| 108 | `2607.05250` TiCodec streaming (Avignon / Nantes) | low (`architectural-novelty`); `neural-codec`, `disentanglement` | SPECOM link and italic note. Table 4 Emilia-DE row repeats Table 1 values, verified and stated as fact. |
| 109 | `2609.23729` TTS-Guard (Zhejiang University and others) | moderate (`architectural-novelty`); `subjective-evaluation` | Four reporting inconsistencies verified in the PDF (threshold 14 fails the paper's own alpha test, P = 0.058; NISQA vs subjective MOS label; section 5 vs appendix E settings). TorToiSe linked `2305.07243`. |
| 110 | `2609.24163` Listen, Critique, and Refine (NTU / NVIDIA) | moderate (`architectural-novelty`); `instruction-conditioned-tts`, `rlhf-speech`, `subjective-evaluation` | 7.15% is the Gemini-judge gain over zero-shot; over RL one-hop only +0.011 CLSP / +1.7. Table VII (self-critique adds little after RL) in a warning. Queue: `spoken-language-model` left off (user). |
| 111 | `2609.24267` StreamTN (NPU / Shenzhen Pimei) | low (`engineering-integration`, `evaluation-contribution`); `related_concepts` empty | PolyNorm / FastThaiG2P precedent, no speech evaluated (warning). SLT sentence. |
| 112 | `2609.24275` community-aware core-set selection (Brac University) | low (`engineering-integration`); `gan-vocoder` | 90 numbers verified; Bangla full-corpus win stated as equal epochs, not equal compute. Queue: level moderate -> low (user). |
| 113 | `2609.24310` Morpho-VITS (UMass Amherst) | low (`architectural-novelty`); `gan-vocoder`, `subjective-evaluation` | 268M vs 97M parameters with no size-matched baseline (warning). |
| 114 | `2609.24688` ECAPA hyperspherical geometry for zero-shot VC (IRCAM / CNRS / Sorbonne) | moderate (`architectural-novelty`); `voice-conversion`, `subjective-evaluation` | **Fixed:** an evidence line said S20 Reg beats every unregularized configuration; random initialization is higher on two metrics, now "trained configuration". |
| 115 | `2609.24771` CycleSpeech (CUHK-SZ / Tsinghua / Amphion) | moderate (`architectural-novelty`); `instruction-conditioned-tts`, `rlhf-speech`, `spoken-language-model`, `multilingual-tts`, `subjective-evaluation` | Gains +4.50/+10.06 over Step-Audio-2-mini; WER/CER cost stated. |
| 116 | `2609.24812` MSI-Bench (Boson AI) | moderate (`evaluation-contribution`, `empirical-benchmark`); `spoken-language-model`; task SCA, evaluation | Only text and tool-call outputs scored, stated. Human study validates the LLM judge, so no `subjective-evaluation`. |
| 117 | `2609.25379` TinyCall (University of Maryland) | low (`engineering-integration`); `neural-codec` | **Fixed:** parameter-ratio range "19x to 96x" -> "about 12x to 96x" (HILCodec 12.4x). ESP32 not evaluated, stated. DCASE header note above. |
| 118 | `2609.04455` Brain2Speech-Net (JHU / UT Dallas / Academia Sinica / Edinburgh) | low (`architectural-novelty`); `subjective-evaluation`; `architecture: [hybrid]` | User triage accept (2026-11-07). Pre-trained VITS not trained here, so no VITS-rule tags. Queue: level moderate -> low (user). |
| 119 | `2609.25707` Interactive TTS (Alibaba ATH Token Foundry) | moderate (`architectural-novelty`); `instruction-conditioned-tts`, `rlhf-speech`, `autoregressive-codec-tts`, `spoken-language-model`, `subjective-evaluation`; task trimmed to TTS | Gemini both selects RSFT samples and judges (warning); CADPO gain 3.82 vs 3.81. |
| 120 | `2609.13814` Realtime-Venus (Ant Group / Tsinghua) | moderate (`engineering-integration`); `spoken-language-model`, `speech-to-speech` | Speech output unevaluated and the decoder frozen (warning); every abstract superlative checked. |
| 121 | `2609.27372` TACT turn-taking benchmark (People Make Things) | moderate (`evaluation-contribution`, `conceptual-contribution`); `spoken-language-model`, `evaluation-metrics` | Metric validated against humans (Spearman 0.81). SLT sentence. |
| 122 | `2609.27378` PALS adversarial defence (People Make Things) | moderate (`architectural-novelty`); `spoken-language-model`, `speech-to-speech` | User triage accept. SLT sentence. Demucs keeps slightly higher clean UTMOS, stated. |
| 123 | `2609.27399` GUARD speaker unlearning (Sungkyunkwan University) | moderate (`architectural-novelty`, `evaluation-contribution`); `zero-shot-tts`, `rlhf-speech`, `flow-matching` | `flow-matching` for the frozen steered CosyVoice2 decoder kept under protocol section 6 (the prompt note was stricter than the rule). TruS linked `2601.20481`. |
| 124 | `2609.17234` self-distilled Japanese pronunciation and accent control (KOWRO) | moderate (`architectural-novelty`); `prosody-control`, `subjective-evaluation` | **Fixed:** Irodori tagged from its model card (flow-matching); changed to `diffusion` as the paper says. Naturalness cost on 3 of 4 backbones (warning). |
| 125 | `2609.25176` Qwen-Audio-3.1-Realtime (Alibaba Token Foundry) | moderate (`engineering-integration`); `spoken-language-model`, `speech-to-speech` | Speech output never measured (warning). **Fixed:** organization normalized to "Alibaba Token Foundry". |

**Queue (user, one at a time):** see the Manual Verification Queue rows below. **Duplicate pages
merged:** the speech-LM survey had two pages (`2410.03751` arXiv, `2025.acl-long.682` ACL, same
paper). User: keep the ACL page (ingested first, 2026-06-01). The arXiv page and its index row were
removed; `2410.03751` is now a dedup pointer (`wiki_page_id`/`canonical_id`, status kept
`ingested` because 6 claim YAMLs and the frozen snapshots cite it); the ACL page gained
`url_preprint` and a Preprint card link; `2609.15759`'s `related_papers` now uses the ACL ID; folding
the claim-YAML evidence is a `BACKLOG.md` item for integration.

Counts: 1,279 pages; Q3 2026 224 ingested, 174 accepted; Q4 2026 23 accepted. Health: ingest
0 errors (1,157 warnings, down 10 with the removed page), metadata 0 errors (13), integrate
0 errors.

### Session 2026-11-30: pre-flight of 25 more and Q3 sweep batches Q3-b40 to Q3-b45 (30 pages)

Pre-flight (2026-11-29 late, user: 25 more in five batches of 5, added to the pre-flighted Q3-b40):
#131-#155, 2026-09-25 to 2026-09-27. No duplicates (title plus author-overlap screen against the
whole corpus; P2PSynCodec vs PACodec `2609.03363` and the X-Pred MeanFlow paper `2609.12728` vs
FlashTTS checked by abstract: different papers), no re-dating, no scope rejections (`2609.30983` and
`2606.09717` are user triage accepts). #138-#155 are the first ISCA-switched Interspeech 2026
pages: a shared source-version block was added to every prompt (ISCA parse primary, `preprint/`
context only, number check against `{id}.peer-reviewed.pdf`, card `Interspeech · 2026 · Conference`,
`url` ISCA and `url_preprint` arXiv, skip the ISCA logo Docling saves as figure-1). The ISCA logo was
figure-1 in every Interspeech parse. Standing block rebuilt as `q3_base_1130.md` (infra 991292c).
Limits checked after each paper; the 5-hour window reset once at 1% (during Q3-b41) and the user
waited out the 94% mark before Q3-b45 (reset 20:30). Batch IDs match the list (30 launches). Agent
runtimes mostly 2-7 min; outliers 14 (#126), 41 (#127), 70 (#132), 70 (#139), 99 (#140) and 15.5
(#145) min.

| # | ID | Result | QC catches and fixes |
|---|---|---|---|
| 126 | `2609.27230` kNN-FM-VC (Stony Brook / Rochester) | low (`architectural-novelty`); `voice-conversion`, `flow-matching`, `self-supervised-speech` | **Fixed:** FreeVC target FAD 2.58 -> 2.80 (agent used FADs). Weak-conversion warning (source SIM above target SIM). |
| 127 | `2609.28906` ReaFlow-TTS (Lanzhou University) | moderate (`architectural-novelty`); `flow-matching`, `emotion-synthesis`, `subjective-evaluation`; architecture adds `VAE` | No `zero-shot-tts`: reference fully masked, no SIM reported. Metadata lists 3 of 6 authors (left unchanged). |
| 128 | `2609.28974` PTQ of TTS across architectures (UX Factory) | moderate (`empirical-benchmark`); `subjective-evaluation`; no architecture | Footnote-3 informal listening test (12 raters, 96 clips) dropped by Docling, found in the PDF. Queue: kept (user). |
| 129 | `2609.29123` accent analogy guidance (ESTsoft) | moderate (`architectural-novelty`, `evaluation-contribution`); `zero-shot-tts`, `diffusion-tts`, `flow-matching`, `subjective-evaluation` | Architecture = guided model families (precedent `2609.01016`). No `multilingual-tts` (training-free sampler). |
| 130 | `2609.30416` FAST-CAP simultaneous S2ST (JHU / NVIDIA) | moderate (`architectural-novelty`, `evaluation-contribution`); `speech-to-speech`, `spoken-language-model`, `autoregressive-codec-tts` | "State of the art" holds only for the larger FAST-CAP-L row; two text/table mismatches stated. Queue: `streaming-tts` removed (user). |
| 131 | `2609.04250` Motion-Omni (PKU / LIGHTSPEED / CUHK-SZ) | moderate (`architectural-novelty`, `dataset-contribution`, `evaluation-contribution`); `spoken-language-model`, `speech-to-speech` | No `subjective-evaluation` (raters judged motion only); GLM-4-Voice units are semantic, not codec tokens. |
| 132 | `2609.22697` COT-TTS (HKUST / NJU / China Mobile / PKU) | moderate (`architectural-novelty`, `dataset-contribution`, `evaluation-contribution`); `emotion-synthesis`, `autoregressive-codec-tts`, `spoken-language-model`, `multilingual-tts`, `subjective-evaluation` | Rater count not reported. No `zero-shot-tts` (no SIM). |
| 133 | `2609.30773` randomized guidance for KAME (Sakana AI / UTokyo) | low (`engineering-integration`); `speech-to-speech`, `spoken-language-model` | All scores from LLM judges, stated. Clean. |
| 134 | `2609.30975` content-representations study (IRCAM / CNRS / Sorbonne) | moderate (`empirical-benchmark`); `self-supervised-speech`, `disentanglement` | Queue: task `[]` -> `[TTS, VC]` (user, precedent `2601.19786`); adds an expected `related_concepts_complete` warning. |
| 135 | `2609.30983` TTS detection evidence (Ewha / KAIST) | low (`empirical-benchmark`); `flow-matching` | User triage accept: detector half marked out of scope in three places. Queue: `zero-shot-tts` removed (user). |
| 136 | `2609.31588` RePlay (BUT / Disney Research) | low (`engineering-integration`); `spoken-language-model`, `speech-to-speech` | Plays pre-recorded lines, no speech generation (stated). Queue: type -> engineering-integration and figure removed (user). |
| 137 | `2609.32843` WhisperVC-AV (DKU / JHU / WHU / CUHK-SZ) | low (`architectural-novelty`); `voice-conversion`, `self-supervised-speech` | Visual branch helps CER only. Clean. |
| 138 | `2606.05739` SFM speaker similarity vs humans (Keio / UTokyo) | moderate (`empirical-benchmark`); `evaluation-metrics`, `self-supervised-speech` | First ISCA-version page; layout verified. Queue: `evaluation-metrics` kept (user). |
| 139 | `2606.05876` P2PSynCodec (USTC / iFLYTEK / Tsinghua) | moderate (`architectural-novelty`); `neural-codec`, `subjective-evaluation` | Warning: the 75% bitrate claim rests on non-significant ABX tests. WavTokenizer overclaim not repeated. |
| 140 | `2606.05892` VoCodec (USTC / Tsinghua) | moderate (`architectural-novelty`); `neural-codec`, `subjective-evaluation` | **Fixed:** two "best unvoiced LSD" statements (StreamCodec 0.620 is lower). Abstract "outperforms" not repeated (BigCodec ahead on three metrics). |
| 141 | `2606.06740` multilingual unit vocoders (NIT Trichy / IIT Madras) | low (`empirical-benchmark`); `gan-vocoder`, `self-supervised-speech`, `multilingual-tts`; task `[TTS]` (codec dropped) | **Fixed:** phoneme-purity superlative narrowed (Hindi lower at 500/1k clusters); the agent reported it but did not edit. |
| 142 | `2606.06743` HybridCodec (IIT Madras) | low (`architectural-novelty`); `neural-codec`, `disentanglement` | RVQ-1 advantage holds only in-domain at 60k. Queue: `self-supervised-speech` removed (training-only teacher, user). |
| 143 | `2606.07015` UniSinger (NWPU / Kuaishou / BIT / CASIA) | moderate (`architectural-novelty`); `singing`, `voice-conversion`, `flow-matching`, `self-supervised-speech`, `subjective-evaluation` | Table 2 vs Table 3 mismatch for the BGM variant verified and stated. |
| 144 | `2606.08843` palindromic zero-shot VC (Independent / OriginAI) | moderate (`architectural-novelty`); `voice-conversion`, `self-supervised-speech`, `gan-vocoder`, `subjective-evaluation` | Table 1 rebuilt (model column lost; Vevo collapses at 60 s). Twelve-sample listening test (warning). |
| 145 | `2606.09050` MeanVC 2 (NWPU / UNSW / WeNet) | moderate (`architectural-novelty`); `voice-conversion`, `flow-matching`, `zero-shot-tts`, `streaming-tts`, `subjective-evaluation` | "211 to 110 ms" compares against the 160 ms setting, stated. Queue: TTS slugs kept on the MeanVC precedent (user). |
| 146 | `2606.09141` FlashTTS (NWPU / Huawei) | moderate (`architectural-novelty`); `streaming-tts`, `zero-shot-tts`, `flow-matching`, `multilingual-tts`, `subjective-evaluation` | Latency-quality trade-off cell by cell; unexplained Table 1 vs Table 2 WER gap stated. |
| 147 | `2606.09717` sarcasm perception study (Groningen) | low (`empirical-benchmark`); `prosody-control`, `subjective-evaluation`, `spoken-language-model` | User triage accept. Queue: `instruction-conditioned-tts` removed, `prosody-control` kept (user). |
| 148 | `2606.10317` SSL-GMMVC (UTokyo) | low (`architectural-novelty`, `conceptual-contribution`); `voice-conversion`, `self-supervised-speech`, `subjective-evaluation` | Table 1 rebuilt (FreeVC row). Paper's "exceeded NC at N>=200" corrected per setting. Queue: type kept (user). |
| 149 | `2606.10591` ContextCodec (Tsinghua) | moderate (`architectural-novelty`); `neural-codec`, `disentanglement`, `subjective-evaluation` | Baselines not retrained or bitrate-matched (warning). |
| 150 | `2606.11611` SARA (Xiamen University / DiDi) | moderate (`architectural-novelty`); `neural-codec`, `flow-matching`, `zero-shot-tts`, `self-supervised-speech`, `subjective-evaluation` | RTF higher than vanilla F5-TTS at equal NFE, stated. Listener count not reported. |
| 151 | `2606.11681` UR-BERT (Yonsei) | moderate (`architectural-novelty`); `multilingual-tts`, `self-supervised-speech`, `gan-vocoder`, `subjective-evaluation` | ISCA drops the arXiv appendix: MOS protocol labelled as from the preprint. Table 3 rebuilt. |
| 152 | `2606.12902` PRISM (Northeastern University) | low (`engineering-integration`); `speech-to-speech`, `emotion-synthesis`, `subjective-evaluation` | Radar chart shows OpenS2S above PRISM on prosodic appropriateness (figure reading). Queue: `prosody-control` removed (user). |
| 153 | `2606.13121` NaturalFlow (SNU / University of Seoul) | moderate (`architectural-novelty`); `speech-to-speech`, `spoken-language-model`, `rlhf-speech`, `subjective-evaluation` | Human test on the high-silence subset only (stated). Queue: `autoregressive-codec-tts` removed (user). |
| 154 | `2606.13450` endpoint anticipation (BUT / CMU) | moderate (`architectural-novelty`, `evaluation-contribution`); `speech-to-speech` | PAR not a win at h=1280, stated cell by cell. |
| 155 | `2606.13507` audio-LLM S2ST data filtering (CUHK-SZ) | low (`engineering-integration`); `speech-to-speech`, `spoken-language-model` | Rows 16-17 label vs §4.2.2 mismatch stated; ISCA PDF omits co-author Nakamura (acknowledged in the paper). |

**Queue (user, one at a time, 12 items):** 8 changes (#130, #134, #135, #136, #142, #147, #152,
#153: see the queue rows) and 4 kept as written (#128, #138, #145, #148). Counts: 1,309 pages; Q3 2026 254 ingested, 144
accepted; Q4 2026 23 accepted. Health: ingest 0 errors, 1,158 warnings (+1, the expected `VC`
without `voice-conversion` on #134).

### Session 2026-11-30/12-01: pre-flight of 25 and Q3 sweep batches Q3-b46 to Q3-b50 (25 pages)

User chose the Q3 sweep; pre-flight of 25 (#156-#180, five batches of 5), all 2026-09-27
ISCA-switched Interspeech 2026 records with `{id}.peer-reviewed.pdf` and a `preprint/` parse. No
duplicates (title plus author-overlap screen against the whole corpus; same-group pairs checked by
abstract: lexical stress vs StressTransfer `2510.13194`, Moshi-Face vs the Japanese full-duplex
Moshi `interspeech-2025-2564`, CAAD vs FlexiSLM, FlowTTS-GRPO vs RRPO: all different papers), no
re-dating. Scope: `2606.16472` (context-aware decoding, speech in, text out, LLM-judged) accepted
by the user on the tool-call (#106) / MSI-Bench (#116) precedent with a warning; `2606.23052` CAAD
is a user triage accept (understanding only, warning); `2606.22009` (Japanese G2P benchmark)
accepted on the PolyNorm / FastThaiG2P precedent. Standing block rebuilt from the current protocol
section 4 (`q3_base_1130b.md`, infra 209a501; it now carries the ISCA and model-card rules).
Limits checked after each paper; the 5-hour window reset three times (the session spanned
2026-11-30 to 2026-12-01). Batch IDs match the list (25 launches). Agent runtimes mostly 2-5 min;
outliers 69 (#161), 29 (#162), 134 (#166), 107 (#168), 85 (#170), 21 (#174) and 95 (#175) min.
Garbled Docling tables rebuilt from the ISCA PDF by the agents: #158, #170, #172, #175, #180.

| # | ID | Result | QC catches and fixes |
|---|---|---|---|
| 156 | `2606.15266` lexical stress in EN-ZH S2ST (CUHK-SZ / Shenzhen Loop Area Institute) | moderate (`evaluation-contribution`, `dataset-contribution`, `engineering-integration`); `speech-to-speech`, `prosody-control`, `evaluation-metrics`, `subjective-evaluation`; task `[SCA, TTS, evaluation]` | Metric-human correlation r = 0.52 written as moderate. Queue: `self-supervised-speech` removed (XLS-R only in the metric's detector, user). |
| 157 | `2606.15267` dynamic prosody prediction in LLM TTS (USTC / iFLYTEK) | moderate (`architectural-novelty`); `prosody-control`, `zero-shot-tts`, `subjective-evaluation` | MOS only comparable; internal-set Emotion ACC below baseline; two non-significant preference tests stated. Queue: both tags kept (user). |
| 158 | `2606.16472` context-aware decoding for spoken dialogue (SNU / University of Seoul) | low (`architectural-novelty`); `spoken-language-model` | User scope accept; text-out warning. Table 1 rebuilt from the PDF. |
| 159 | `2606.16969` low-frame-rate codec degradation (CMU Africa) | moderate (`negative-result`, `empirical-benchmark`); `neural-codec` | Matched-K runs also see more audio per example (confound, warning). |
| 160 | `2606.18072` one-step MeanFlow Token2Wav (CUHK / Tencent / HKUST) | low (`architectural-novelty`); `flow-matching`, `gan-vocoder`, `subjective-evaluation` | 17x faster, worse on every quality metric; not data-matched (warning). Queue: `gan-vocoder` kept, level moderate -> low (user). |
| 161 | `2606.18485` MagpieTTS-LF (NVIDIA) | low (`architectural-novelty`); `autoregressive-codec-tts` | Qwen3-TTS higher TitaNet SSIM; worst boundary ΔF0; test-set naming inconsistency stated. Queue: level moderate -> low (user). |
| 162 | `2606.19209` FineCombo-TTS (Tsinghua / Inner Mongolia University / Tencent) | moderate (`architectural-novelty`, `dataset-contribution`); 6 slugs | Prosody WER worse; single self-adapted baseline; in-distribution test (warning). |
| 163 | `2606.19792` phoneme addition in fine-tuning (CyberAgent / Nagoya University) | low (`negative-result`, `empirical-benchmark`); `transformer-enc-dec-tts` | Figure-only results; approximate plot readings checked against Fig. 3. Queue: level kept low (user). |
| 164 | `2606.19951` human vs MOS-predictor discrepancies (NITech / LY) | moderate (`empirical-benchmark`, `evaluation-contribution`); `evaluation-metrics`, `subjective-evaluation` | §3.5.3 text vs Table 4 mismatch verified in the PDF and stated. |
| 165 | `2606.20218` Zero-VC (CUHK-SZ / Transsion / Amphion) | moderate (`architectural-novelty`); 6 slugs | **Fixed:** `streaming-tts` added (streaming-VC precedent: MeanVC, RT-VC, Stream-Voice-Anon). Queue: `disentanglement` kept (user). |
| 166 | `2606.20266` RTFree-F5 (KAIST / UIUC) | moderate (`architectural-novelty`); `flow-matching`, `zero-shot-tts`, `self-supervised-speech` | Baseline not given the extra fine-tuning (warning); 58%/87% WER drops are against the original atypical recordings. Queue: type kept (user). |
| 167 | `2606.20457` classifier repurposed for diffusion (Hamburg) | low (`architectural-novelty`); `diffusion-tts`; task `[TTS]` fallback | SC09 spoken digits, not text-to-speech (stated); FAD worse than the U-Net. Added to the BACKLOG no-text-input task item. |
| 168 | `2606.20650` EmoInstruct-TTS (USTC / iFLYTEK / Huawei) | moderate (`architectural-novelty`); `emotion-synthesis`, `instruction-conditioned-tts`, `flow-matching`, `subjective-evaluation` | ECS is the authors' own embedding; CosyVoice3 ahead on SSMOS (3 of 4) and WER. ESD reference is the ICASSP 2021 paper, not `2105.14762` (left unlinked; #162 checked, correct). |
| 169 | `2606.21053` elder-facing Cantonese TTS (CUHK / Tencent Hunyuan) | low (`architectural-novelty`); `rlhf-speech`, `subjective-evaluation` | Wilcoxon tests verified in the text; ground truth has worse SER than the systems (ASR limit). |
| 170 | `2606.21157` SDP-Codec (KAIST) | moderate (`architectural-novelty`); `neural-codec`, `voice-conversion`, `disentanglement`, `self-supervised-speech`, `subjective-evaluation` | Table 2 (MOS) rebuilt by the agent and re-checked row by row. DualCodec linked as `interspeech-2025-0468`. |
| 171 | `2606.21343` voice-reconstruction evaluation framework (Edinburgh) | moderate (`evaluation-contribution`, `empirical-benchmark`); `zero-shot-tts`, `subjective-evaluation`, `evaluation-metrics` | §6 PER text vs Table 2 mismatch verified; TTSDS2 authorship overlap stated neutrally. |
| 172 | `2606.21882` S5-TTS (NVIDIA) | moderate (`architectural-novelty`); `streaming-tts`, `autoregressive-codec-tts`, `zero-shot-tts`, `subjective-evaluation` | The agent corrected two rankings in the prompt (SSIM third, UTMOS fourth); 20 Prolific raters and released-checkpoint baselines verified in the PDF. |
| 173 | `2606.21888` ProsoCodec (KAIST / Chung-Ang / CUHK) | moderate (`architectural-novelty`); `voice-conversion`, `neural-codec`, `flow-matching`, `subjective-evaluation` | Needs the source transcript (WER 86.6% without it, warning). MELLE linked as `2025.acl-long.65` (pair already in BACKLOG). |
| 174 | `2606.21893` AugCodec (Amazon) | moderate (`architectural-novelty`); `neural-codec`, `disentanglement`, `self-supervised-speech` | Lowest VC target similarity in every group; truncated / retrained baselines stated. Queue: `disentanglement` kept (user). |
| 175 | `2606.21970` Moshi-Face (Nagoya University) | low (`architectural-novelty`); `spoken-language-model`, `speech-to-speech` | Free-run lip sync near the random bound; UTMOS 3.08 -> 1.75 from fine-tuning data. Queue: level kept low (user). |
| 176 | `2606.22009` LLM G2P benchmark, Japanese (CyberAgent) | moderate (`empirical-benchmark`); `related_concepts` empty | StreamTN / `2604.11803` empty-list precedent. Abstract "below 0.52%" vs minimum 0.52 stated. |
| 177 | `2606.22811` Bagpiper-TTS (CMU / LY / NVIDIA) | moderate (`engineering-integration`, `dataset-contribution`); `instruction-conditioned-tts`, `autoregressive-codec-tts`, `singing`, `subjective-evaluation`; task `[TTS, singing]` | LLM judge and MTurk humans rank in opposite orders (stated); release footnote verified. |
| 178 | `2606.23052` CAAD (NTU) | low (`architectural-novelty`); `spoken-language-model` | User triage accept; understanding-only warning; faithful-context accuracy drop stated. |
| 179 | `2606.23176` Lombard-effect synthesis (KIT / CMU) | low (`engineering-integration`); `flow-matching`, `prosody-control`, `subjective-evaluation` | **Fixed:** baseline WER minimum 2.24% -> 2.11% (alpha 0.9, beta 0.9) in frontmatter and prose (agent flagged its own wrong cell; checked against Fig. 2). Queue: type kept (user). |
| 180 | `2606.23190` FlowTTS-GRPO (Alibaba Tongyi Lab) | moderate (`architectural-novelty`); `flow-matching`, `rlhf-speech`, `zero-shot-tts`, `multilingual-tts`, `subjective-evaluation` | Tables 2-3 rebuilt; CV3 intelligibility not improved; baseline rows apparently copied (F5-TTS row differs from the authors' step-0 run). |

**Queue (user, one at a time, 12 items):** 3 changes (#156 `self-supervised-speech` removed; #160
and #161 level moderate -> low) and 9 kept as written (#157 x2, #160 `gan-vocoder`, #163, #165,
#166, #174, #175, #179). Counts: 1,334 pages; Q3 2026 279 ingested, 119 accepted; Q4 2026 23
accepted. Health: ingest 0 errors, 1,158 warnings; metadata 0 errors (13).

### Session 2026-12-01/02: pre-flight of Q3-b51 to Q3-b55, EMNLP 2026 finding, batch Q3-b51 (#181-#185)

Pre-flight of 25 (#181-#205) from `2606.23285`. Scope calls (user, 2026-12-01): ParaPairAudioBench `2606.24648` and StanceBench `2607.22658` accepted (LALM-judge benchmarks built on human speech, evaluation methodology for speech generation); PINT `2607.19033` accepted at low. `2607.22304` and `2607.26350` were already ticked accept in triage. DuraS2ST `2609.33742` verified as EMNLP 2026 main (`2026.emnlp-main.1525`, 10/10 authors), switched to the ACL version and re-dated Q3 -> Q4 (2026-10-24); re-parse deferred to the Q4 sweep. EMNLP 2026 (October 24-29) is published and was never fetched: impact recorded in `BACKLOG.md` (at least 14 Q3 and 4 Q2 pages move to Q4; blocker for the Q2 manifest freeze; about 25-30 in-scope papers missing).

**Batch Q3-b51 (#181-#185):** all five ISCA-switched Interspeech 2026 pages; QC and the PDF decimal check pass on all five; IDs checked against the list.

| # | Paper | Significance and concepts | QC notes |
|---|---|---|---|
| 181 | `2606.23285` GSLM segmentation width and cluster size (University of Tokyo / Keio) | moderate (`empirical-benchmark`); `spoken-language-model`, `self-supervised-speech`, `gan-vocoder`, `subjective-evaluation`, `evaluation-metrics` | Follow-up of `interspeech-2025-0310`, linked, not a duplicate. VITS rule applied (u2s models trained). Plot readings and the Mann-Whitney footnote checked. |
| 182 | `2606.24648` ParaPairAudioBench (Hongik / SNU / NAVER Cloud / KAIST) | moderate (`evaluation-contribution`); `spoken-language-model`, `evaluation-metrics` | Table 3 human row rebuilt (merged into the header by Docling). "32%p" gap labelled as derived. Paper's `[[Tie]]` kept out of the page. Queue: `evaluation-metrics`. |
| 183 | `2606.25403` CrossAccent-TTS (Sony Research India) | low (`architectural-novelty`); `autoregressive-codec-tts`, `multilingual-tts`, `subjective-evaluation` | Baselines' identical AccLeak/AccSim cells reported as printed. MOS and intensity bar values checked against the figures. Neucodec `2509.09550` linked. No `disentanglement` (GRL not ablated). Queue: `multilingual-tts`. |
| 184 | `2606.25424` OscillaTTS (Sony Research India) | low (`architectural-novelty`); `diffusion-tts`, `gan-vocoder`, `emotion-synthesis`, `subjective-evaluation` | Table 1 rebuilt (two values per cell). F0-RMSE written as ties (0.35 with Grad-TTS, FastSpeech 2, BigVGAN). BigVGAN input unstated, said so. |
| 185 | `2606.26534` VoiceTTA (HKUST (Guangzhou) / Tencent) | moderate (`architectural-novelty`); `flow-matching`, `zero-shot-tts`, `rlhf-speech`, `speaker-adaptation`, `subjective-evaluation` | Table 1 scenario labels rebuilt from the PDF. N-MOS not best (CosyVoice), WER not best on two scenarios, both stated. Averaged row is not the unweighted mean; quoted as printed. Agent runtime about 43 min. |

Progress: corpus 1,339 pages; Q3 284 ingested, 113 accepted; Q4 24 accepted.

**Batch Q3-b52, partial (#186-#189; stopped at 83% weekly usage, #190 `2607.04195` next):** all four ISCA-switched Interspeech 2026 pages; QC and the PDF decimal check pass on all four.

| # | Paper | Significance and concepts | QC notes |
|---|---|---|---|
| 186 | `2606.31365` Probing-based disentanglement evaluation (Fraunhofer IIS / AudioLabs Erlangen) | low (`evaluation-contribution`); `neural-codec`, `disentanglement` | Evaluates the authors' AT codec `2510.13221`. The page's note that two unquantized AT rows show positive room-parameter gaps against the text's "consistently" was verified in the PDF figure table (row order anchored by the +0.568 speaker gap). |
| 187 | `2606.31729` Naturalness vs appropriateness (Iconic / TUM / KTH / Imperial) | moderate (`evaluation-contribution`); `subjective-evaluation`, `evaluation-metrics` | 150 raters, Krippendorff's alpha 0.2. Steered away from two same-name pages: corpus "MELD" `2605.29859` is a speech LM, and `icassp-2010-stoi` is not the cited TASLP STOI paper. |
| 188 | `2607.00363` Unified guidance for flow matching (Zuoyebang) | moderate (`architectural-novelty`); `flow-matching`, `zero-shot-tts`, `voice-conversion`, `disentanglement` (added at the queue) | Table 1 merged rows rebuilt. DG alone has the highest SIM; TTS WER slightly worse than the base; no listening test. Text gives 0.808 for a cell the table prints as 0.850 (verified). Agent runtime about 2.5 h. |
| 189 | `2607.01965` Phonology-informed evaluation of MMS Assamese TTS (IIT Guwahati) | low (`evaluation-contribution`); `evaluation-metrics` (added at the queue) | The paper's "0.142; 40/199" divides by all 281 tokens (footnote gives 20.1%); the page states both bases. Do not link PESQ/STOI pages (different papers cited). |

Progress: corpus 1,343 pages; Q3 288 ingested, 109 accepted; Q4 24 accepted.

**Queue (user, one at a time, 2026-12-02):** `2606.24648` keep `evaluation-metrics` (a benchmark of automatic judges checked against humans); `2606.25403` keep `multilingual-tts` (cross-lingual framing); `2607.00363` add `disentanglement` (explicit, ablated data-guidance mechanism; the rule's mechanism list is not closed); `2607.01965` add `evaluation-metrics` (overrides the human-judgment validation bar for this page). Both additions re-checked with `qc.py`.

### Session 2026-12-07/12: #190, Q3-b53 to Q3-b55, pre-flight and ingest of Q3-b56 to Q3-b58 (31 pages)

Ingested #190 `2607.04195` and the pre-flighted Q3-b53 to Q3-b55 (#191-#205), then pre-flighted 15
more (#206-#220) and ingested them. QC and the PDF decimal check pass on all 31; IDs checked against
the list. Paused once at 91% of the 5-hour window and resumed after the reset (queue taken meanwhile).
The scratchpad was wiped twice mid-session; the standing block, `mk.py` and notes were rebuilt from
the transcript (protocol section 8 note).

**Pre-flight (Q3-b56 to Q3-b58):** all ISCA-only Interspeech 2026 records (2026-09-27), arXiv twins
searched by title. Phonikud: `interspeech-2026-0604` is the Interspeech version of the ingested
`2506.12311` (Q2 2025, date frozen): user approved recording it as a duplicate
(`docs/records/2026-12-12-phonikud-peer-reviewed-version.yaml`, `migrate_peer_reviewed_versions.py`),
the ISCA record rejected with `canonical_id`, the page gained the Interspeech venue, ISCA link and
italic note. Three ISCA-only records have an arXiv twin, recorded as `url_preprint` and
`source_ids.arxiv` (user approved): `-0709` (`2611.20822`), `-0803` (`2609.25411`), `-0843`
(`2609.10025`); their cards carry `[→ Preprint]`. `-0709` also got `preprint_date`/`version_date`
from the arXiv API (metadata health check).

| # | Paper | Significance and concepts | QC notes |
|---|---|---|---|
| 190 | `2607.04195` FocalSE noisy-environment codec adaptation (Wuhan University) | low (architectural-novelty); `neural-codec` | Queue: `disentanglement` left out. |
| 191 | `2607.04515` Efik TTS (Univ. of Cross River State / Calabar / ML Collective) | low (dataset, benchmark); `gan-vocoder`, `subjective-evaluation`, `fine-tuning` | Agent dropped `fine-tuning`; main session restored it. |
| 192 | `2607.06986` MMGenre (Renmin / CMU) | moderate (evaluation, dataset); `singing`, `subjective-evaluation`, `evaluation-metrics` | |
| 193 | `2607.14310` Dialogs Russian conversational corpus (Langswap) | low (dataset); `gan-vocoder`, `subjective-evaluation` | Queue: task `[TTS, SCA]` (SCA restored). |
| 194 | `2607.16657` HARP (Georgia Tech / CUHK / Tencent Music) | moderate (architectural-novelty); `neural-codec`, `subjective-evaluation` | |
| 195 | `2607.19033` PINT invariant tokenization (nyra health) | low (architectural-novelty); `self-supervised-speech`, `neural-codec`, `disentanglement` | Queue: authors reduced to Laurin Wagner per the ISCA proceedings (user checked), italic note; metadata left as fetched. |
| 196 | `2607.20951` Designed Vocalizations (NC AI / Sogang) | low (dataset, evaluation); `voice-conversion`, `subjective-evaluation` | |
| 197 | `2607.22304` voice-cloning paralinguistics (thymia / Edinburgh / Southampton) | moderate (benchmark); `zero-shot-tts` | task `[TTS, evaluation]`. |
| 198 | `2607.22658` StanceBench (JHU / Amazon) | low (evaluation); `spoken-language-model`, `evaluation-metrics` | task `[evaluation]`. |
| 199 | `2607.26350` training-language sensitivity of SSL tokenizers (AIST / CMU) | low (benchmark); `neural-codec`, `self-supervised-speech` | |
| 200 | `2608.00011` DLLM-TTS (Smallest.ai) | low (architectural-novelty); `diffusion-tts`, `autoregressive-codec-tts`, `zero-shot-tts`, `subjective-evaluation` | Queue: level moderate -> low, Field Significance sentence added. |
| 201 | `2608.00998` personalized emotional TTS (NAIST) | low (architectural-novelty); `emotion-synthesis`, `diffusion-tts`, `subjective-evaluation`, `self-supervised-speech` | |
| 202 | `2608.08362` CtrlSpeech (UT Austin / Amazon) | low (architectural-novelty); 6 slugs incl. `flow-matching` | |
| 203 | `2609.33362` Script to Drama (NWPU) | moderate (architectural-novelty, benchmark); 6 slugs incl. `fine-tuning` | Two paper inconsistencies verified in the PDF (57 vs 58 stories; a human-count row summing to 91). |
| 204 | `2609.33810` speaking-rate activation steering (AGIGO / ETH / Sapienza / UZH) | moderate (architectural-novelty); `prosody-control`, `autoregressive-codec-tts`, `subjective-evaluation` | Agent caught my note error (VALL-E, not VALL-E 2). |
| 205 | `2609.33899` NSV-Shift (UC San Diego) | low (evaluation); `spoken-language-model`, `speech-to-speech` | |
| 206 | `interspeech-2026-0048` CFLOW-VC (Anhui) | low (architectural-novelty); 5 slugs incl. `disentanglement` | |
| 207 | `interspeech-2026-0131` Yue Opera SVS benchmark (Xiamen / Alibaba) | low (dataset, benchmark); `singing`, `flow-matching`, `subjective-evaluation` | |
| 208 | `interspeech-2026-0378` Phy-VC (Magdeburg / Birmingham) | moderate (architectural-novelty); `voice-conversion`, `self-supervised-speech`, `subjective-evaluation` | |
| 209 | `interspeech-2026-0390` TOPI challenge (UTEP / BGU / Northeastern / CUHK-SZ) | moderate (evaluation, benchmark); `speech-to-speech`, `subjective-evaluation`, `evaluation-metrics` | |
| 210 | `interspeech-2026-0409` face-based zero-shot TTS (Tianjin / Tianjin Univ. of Technology) | low (architectural-novelty); `zero-shot-tts`, `gan-vocoder`, `subjective-evaluation` | |
| 211 | `interspeech-2026-0446` active sampling for pairwise listening tests (Edinburgh / NRC Canada) | moderate (evaluation); `subjective-evaluation` | |
| 212 | `interspeech-2026-0449` TDScore (Le Mans) | moderate (evaluation); `evaluation-metrics`, `self-supervised-speech` | |
| 213 | `interspeech-2026-0616` K-DIALECT (Sungkyunkwan / Jaume I) | low (architectural-novelty); `prosody-control`, `zero-shot-tts`, `subjective-evaluation` | Main session corrected a wrong "largest gains" sentence (G-SHAPE and MOD, not F-SCALAR). |
| 214 | `interspeech-2026-0709` No-Shot TTS (KTH / UC Berkeley) | moderate (benchmark); `zero-shot-tts`, `subjective-evaluation`, `evaluation-metrics` | `[→ Preprint]` `2611.20822`. |
| 215 | `interspeech-2026-0747` application context in evaluation (Bielefeld) | moderate (evaluation, benchmark); `subjective-evaluation` | A "reversed CrI" in my notes was a minus sign dropped by Docling (protocol note). |
| 216 | `interspeech-2026-0796` low-latency VC expressivity (Aalborg / Khora & Heka VR / DTU) | low (architectural-novelty); 5 slugs incl. `streaming-tts` | Streaming VC carries `streaming-tts` (Zero-VC precedent). |
| 217 | `interspeech-2026-0803` learnable CFG null embeddings (Cantina Labs) | moderate (architectural-novelty); 4 slugs | `[→ Preprint]` `2609.25411`. |
| 218 | `interspeech-2026-0843` SCNet (Tencent / UESTC) | moderate (architectural-novelty); `gan-vocoder`, `subjective-evaluation` | `[→ Preprint]` `2609.10025`. |
| 219 | `interspeech-2026-0878` personalized DAC compression (ETRI / UIUC) | low (architectural-novelty); `neural-codec`, `subjective-evaluation` | MUSHRA values are approximate figure readings, checked against the plot. |
| 220 | `interspeech-2026-0887` Korean G2P precision (Hyundai Motor Group) | low (benchmark); `gan-vocoder` | Speedup stated as 4.7x, 8.7x and 8-fold in the paper (times give about 4.8x); text p = 0.960 vs figure 0.937; both stated. |

Progress: corpus 1,374 pages; Q3 319 ingested, 77 accepted, 240 rejected; Q4 24 accepted.

**Queue (user, one at a time, 2026-12-07 and 2026-12-12; 24 items, 3 page changes):** `2607.14310`
task `[TTS, SCA]`; `2607.19033` one author per the ISCA proceedings; `2608.00011` level low. Kept as
written: `2607.04195` no `disentanglement`; `2607.04515` `fine-tuning`; `2607.06986`
`evaluation-metrics` and moderate; `2607.16657` moderate; `2607.19033` `disentanglement`;
`2607.22304` task; `2607.22658` task, `evaluation-metrics`, low; `2608.00998` tags as is;
`2608.08362` tags, low; `2609.33362` `fine-tuning` not `multilingual-tts`, moderate; `2609.33810` no
`zero-shot-tts`; `-0048` `disentanglement`; `-0390` `evaluation-metrics`, moderate; `-0446`
moderate; `-0449` `self-supervised-speech`; `-0616` no `disentanglement`; `-0709` both; `-0803`
moderate; `-0843` moderate; `-0878` no `speaker-adaptation`; `-0887` `empirical-benchmark`. New
P2 item "Text Front-End Concept" in `BACKLOG.md` (no G2P/front-end slug; `-0887` carries only
`gan-vocoder`).

### Session 2026-12-12 (second part): pre-flight of Q3-b59 to Q3-b63, ingest of Q3-b59 to Q3-b63, pre-flight and ingest of Q3-b64/b65 (35 pages)

Pre-flighted 25 ISCA-only Interspeech 2026 records (#221-#245, user-confirmed list): corpus title
and author screen (no later-version duplicates), arXiv twin search by exact title, then by title
words and first-author surname for the 15 without a hit. 10 twins found and recorded as
`url_preprint` (+ `source_ids.arxiv`, `preprint_date`, `version_date` for the 5 new ones):
`-0894` `2611.40840`, `-0942` `2407.04291` (v1 2024-07-05, v4 2026-08-28), `-1086` `2509.13049`,
`-1338` `2610.15453`, `-1613` `2610.12958`; and `-0919`, `-0930`, `-1227`, `-1407`, `-1596` linked to
their already rejected arXiv duplicates. Scope: `-0894` listener study of TTS output (precedent),
`-1479` accepted in triage (2026-11-01). Standing block `q3_base_1212.md` (infra 38f08da). Usage
checked between papers (user): 52% -> 82% of the 5-hour window over the pre-flight and Q3-b59, 88% after #226.

| # | Paper | Significance and concepts | QC notes |
|---|---|---|---|
| 221 | `interspeech-2026-0894` listenability across text registers (QUT / Univ. Grenoble Alpes) | low (benchmark); `subjective-evaluation` | Docling table numbers shifted by one; WStE missing from the §3.3 list in the PDF itself. Queue: two limitations are the agent's own reading (stimulus length, recall ceiling). |
| 222 | `interspeech-2026-0919` direction-following TTS (NTT) | moderate (architectural-novelty); `instruction-conditioned-tts`, `flow-matching`, `transformer-enc-dec-tts`, `subjective-evaluation` | Claims per speaker group (Full ties Recorded on seen, trails on unseen). |
| 223 | `interspeech-2026-0930` Poly-InstructTTS (ZuoYeBang) | moderate (architectural-novelty, evaluation); 6 slugs incl. `flow-matching`, `speaker-adaptation` | Not best overall: top on base RP and I-MOS only. Paper's baseline citation numbers mismatch (PromptTTS [14] is PromptTTS 2), noted on the page. |
| 224 | `interspeech-2026-0942` sub-center speaker embeddings (JHU / UT Dallas / CMU) | moderate (architectural-novelty); `voice-conversion`, `gan-vocoder`, `subjective-evaluation` | Page task `[VC]` (metadata `[TTS]` left as fetched). Text's "second-best on VoxCeleb1-E" is third in Table 1, both stated. ABX values checked against Figure 2. |
| 225 | `interspeech-2026-0998` PolyBench (Samsung) | moderate (evaluation, benchmark); `evaluation-metrics` | Table 2 rebuilt from the PDF (Docling merged two columns). Paper's 23.3% DictWords gap matches no best-worst LLM-TTS pair (22.53 from cells), stated neutrally. |
| 226 | `interspeech-2026-1069` ElasticDLM (Tsinghua SIGS / Ant Group) | moderate (architectural-novelty); `diffusion-tts`, `zero-shot-tts`, `multilingual-tts`, `subjective-evaluation` | Authors' "best N-MOS on both sets" holds for English only (zh 4.20 < MaskGCT-GT 4.23), stated per set. Agent notes the MaskGCT page `2409.00750` carries `autoregressive-LM` for a masked generative model (not changed). |
| 227 | `interspeech-2026-1086` Spiking Vocos (Xi'an Jiaotong / IOA CAS) | moderate (architectural-novelty); `gan-vocoder`, `subjective-evaluation` | Energy is a theoretical 45 nm estimate (warning callout). Metadata author "Xingyu Yang" vs PDF/arXiv "Xinyu Yang": page uses the PDF, metadata left as fetched. |
| 228 | `interspeech-2026-1224` PIRA tonal codec adapter (National Tsing Hua) | moderate (architectural-novelty); `neural-codec` | Tables 1-2 rebuilt from the PDF; F0 side information has no bitrate-matched baseline (warning callout). |
| 229 | `interspeech-2026-1227` instruction-supervision drift (BUPT / Li Auto) | moderate (engineering-integration); `instruction-conditioned-tts`, `fine-tuning`, `prosody-control`, `subjective-evaluation` | Agent wrongly called `fine-tuning` an invalid slug and dropped it; main session restored it (protocol note). Paper's "monotonic" drift-accuracy link is not monotonic in its own numbers, stated neutrally. |
| 230 | `interspeech-2026-1242` TC-DBI (Tsinghua SIGS / Ant Group) | moderate (architectural-novelty); `flow-matching`, `zero-shot-tts`, `multilingual-tts`, `subjective-evaluation` | Review flag: level low vs moderate. WER gains 0.06 / 0.12 points; zh N-MOS within CI. |
| 231 | `interspeech-2026-1338` BridgeCodec (Tsinghua SIGS / Huawei) | low (architectural-novelty); `neural-codec`, `subjective-evaluation` | "Universal interoperability" untested: one self-trained AudioCraft pair with the same latent size and frame rate (warning callout). WER above both endpoints. |
| 232 | `interspeech-2026-1407` VAD-conditioned dubbing TTS (AppTek) | moderate (architectural-novelty); `flow-matching`, `prosody-control`, `subjective-evaluation` | English output only: no `multilingual-tts`; no SIM: no `zero-shot-tts`. Table 2 caption (40 ratings) vs Figure 5 caption (3,840 ratings) both stated. WER 8.5 -> 13.9 given without "slight". |
| 233 | `interspeech-2026-1443` te reo Māori TTS process (Te Hiku Media) | low (conceptual); none | Zero-metric paper: user decided to ingest at low (2026-12-13). Review flag: empty `related_concepts`. |
| 234 | `interspeech-2026-1479` racial identity in TTS voices (UC San Diego / UC Berkeley) | low (benchmark); `subjective-evaluation` | Accepted in triage (2026-11-01). Classifier chance level not reported, stated. |
| 235 | `interspeech-2026-1513` OTAFlow (Zhejiang) | moderate (architectural-novelty); `instruction-conditioned-tts`, `flow-matching`, `emotion-synthesis`, `subjective-evaluation` | Best on style metrics only; in-domain model vs general pretrained baselines; listener count not reported. |
| 236 | `interspeech-2026-1521` emotional-TTS listener-rating dataset (NICT / A*STAR / Nagoya) | moderate (dataset, evaluation); `subjective-evaluation`, `emotion-synthesis` | Review flag: `evaluation-metrics` left out (existing predictors tested zero-shot). Dataset announced without a link (warning callout). |
| 237 | `interspeech-2026-1531` SaVE-Beam (HIT / Tsinghua / Zhejiang) | moderate (architectural-novelty); `autoregressive-codec-tts`, `zero-shot-tts`, `multilingual-tts`, `subjective-evaluation` | Authors' 3.9x-5.1x speedup vs cells 3.9x-5.2x, both stated; "w/o HRC" ablation row has no values. |
| 238 | `interspeech-2026-1579` vowel-space metrics (Auckland) | low (evaluation); `evaluation-metrics`, `subjective-evaluation` | Main session corrected a wrong "lowest MAS after step 0" sentence (step 1,000 is lower) flagged by the agent itself. Correlations over 8 checkpoints per accent. |
| 239 | `interspeech-2026-1596` MeanVoiceFlow2 (NTT) | moderate (architectural-novelty); `voice-conversion`, `flow-matching`, `subjective-evaluation` | Table 4 rebuilt from the PDF. Review flag: `disentanglement` left out. Agent ran about 66 minutes. |
| 240 | `interspeech-2026-1613` Emo-BPO (William & Mary / Emory / George Mason) | low (architectural-novelty); `emotion-synthesis`, `diffusion-tts`, `subjective-evaluation` | CosyVoice 2 has the lower WER (3.77 vs 3.84), stated. AB-test values checked against Figure 2. Review flag: `rlhf-speech` left out (no reward model). |
| 241 | `interspeech-2026-1777` Spashta Audio-Bench (IIT Jodhpur / EkStep) | low (benchmark); none | Tables rebuilt from the PDF; predicted MOS only, no listeners (warning callout). Two text-vs-table gaps stated as cell facts (Telugu 41.09 vs "no Dravidian language below 45%"; Kokoro FAD 21.19 cited as a positive example). Review flag: empty `related_concepts`. |
| 242 | `interspeech-2026-1798` EO-LoRA + Flow-DGPO (SJTU / Ping An) | moderate (architectural-novelty); 6 slugs incl. `fine-tuning`, `rlhf-speech` | EmoCtrl-TTS rows copied from its paper (~87k h vs 50 h, warning callout); Flow-DGPO MOS gains within CIs. |
| 243 | `interspeech-2026-1881` ChatScorer + Rank3DPO (Tianjin / Banma) | moderate (architectural-novelty, evaluation); `rlhf-speech`, `autoregressive-codec-tts`, `evaluation-metrics`, `subjective-evaluation` | BadRate partly circular (ChatScorer is also the reward; warning callout). Table 1 vs 2 cell mismatches (DPO CER 1.21 vs 1.28; GRPO BadRate 10.47 vs 10.83) stated. Agent's `autoregressive-codec-tts` doubt resolved by the main session (CosyVoice 2's page carries it). |
| 244 | `interspeech-2026-1882` nasal electrolarynx ELVC (Academia Sinica / NTU / NCU / NCKU Hospital) | low (benchmark, engineering); `voice-conversion`, `self-supervised-speech`, `subjective-evaluation` | Tables rebuilt; Figure 4 A/B values checked against the image. Uncited related page `2606.01905` linked as such. |
| 245 | `interspeech-2026-1942` one-shot personalized ELVC (Academia Sinica / NCKU Hospital) | low (benchmark, engineering); `voice-conversion`, `fine-tuning`, `subjective-evaluation` | Feature cascade helps Seed-VC only (stated). Same-group page `-1882` linked as uncited companion. |
| 246 | `interspeech-2026-2018` CraftTTS (BUPT / Hello Group) | moderate (architectural-novelty); 6 slugs incl. `prosody-control`, `rlhf-speech` | CER rises 6.36 -> 7.01% (paper says "slightly lower"), stated correctly; STMOS best is +SFT. Agent: level could be low (only baseline is its backbone). Agent ran ~80 min. |
| 247 | `interspeech-2026-2050` Indic speaker adaptation (IIT Mandi / Madras / Kharagpur) | low (engineering-integration); `speaker-adaptation`, `multilingual-tts`, `transformer-enc-dec-tts`, `subjective-evaluation` | Kharagpur added to the org (page 1). IN-F5 `-3366` kept as ID only (accepted, no page). Several text-vs-table gaps stated (Marathi SECS, 53x vs 12-36x, 21.8% vs ~21.5%). |
| 248 | `interspeech-2026-2055` SALT Korean allophone tokens (CBS / Sogang) | low (engineering-integration); `fine-tuning`, `subjective-evaluation` | SALT-N CER (3.30) below the recordings' (3.88), stated. Review flag: type fit for a text-front-end representation (no front-end slug, BACKLOG P2). |
| 249 | `interspeech-2026-2090` MinFlow-SVC (Xinjiang) | moderate (architectural-novelty); 6 slugs incl. `singing`, `disentanglement` | Test set is OpenSinger zero-shot, SMOS 4-point (agent corrected my notes). Main session corrected a CI sentence (SMOS intervals do overlap). |
| 250 | `interspeech-2026-2150` one-to-many EL2NL VC (RIKEN / Osaka / ATR / NII) | low (engineering-integration); `voice-conversion`, `gan-vocoder`, `subjective-evaluation` | Not the same group as `-1882`/`-1942` (my pre-flight note was wrong); linked as uncited related work. Same 100 EL utterances used for fine-tuning and test, no held-out split stated. |
| 251 | `interspeech-2026-2165` AudioNoisePrints (NRC Canada / UBC) | moderate (engineering-integration, benchmark); `flow-matching`, `diffusion-tts` | Echo defeats it (0.50 vs AudioSeal 1.0); no quality metric reported; Figure 2/3 readings checked against the images. Review flag: level low vs moderate. |
| 252 | `interspeech-2026-2284` emphasis control for F5-TTS (Tsinghua SIGS / StepFun) | moderate (architectural-novelty); `prosody-control`, `rlhf-speech`, `fine-tuning`, `flow-matching`, `subjective-evaluation` | WPT prominence is the DPO ranking signal, the GRPO reward and the headline metric (warning callout). Subjective test vs CosyVoice only. |
| 253 | `interspeech-2026-2304` Tangkhul and Maring TTS (NIT Manipur) | low (dataset, benchmark); `transformer-enc-dec-tts`, `gan-vocoder`, `subjective-evaluation` | One female speaker per language; rater count and dataset release not stated (warning callout); StyleMelGAN description attributed to the paper. |
| 254 | `interspeech-2026-2384` ARTIST Indic-to-English S2ST (IIIT-Delhi) | moderate (architectural-novelty); `speech-to-speech` | Task [TTS] per the direct-S2ST precedent (metadata [SCA]; corpus split between TTS and SCA for S2ST). No speech-quality evaluation and scoring method unspecified (warning callout). Hindi hours 314 vs 355.69, Gujarati COMET exception stated. |
| 255 | `interspeech-2026-2412` dual-model preference optimization + CFG (Ping An / SJTU) | moderate (architectural-novelty); `rlhf-speech`, `flow-matching`, `zero-shot-tts`, `multilingual-tts`, `subjective-evaluation` | Dual-model effect confounded with the improved CFG (warning callout); Table 2 WER 2.86 vs Table 1 2.87 stated. |

**Pre-flight Q3-b64/b65 (#246-#255, user-confirmed 2026-12-13):** no corpus duplicates (title look-alikes `2609.27599` EmphTTS and `2504.02407` F5R-TTS are different papers); one arXiv twin, `-2165` -> its rejected duplicate `2608.22186` (url_preprint set); all in scope (`-2165` watermarking, `-2384` S2ST). Note for later: IN-F5 `interspeech-2026-3366` is likely the retitled Interspeech version of arXiv 2505.20693 "Phir Hera Fairy" (same authors; not in the corpus): verify at its pre-flight.

Progress: corpus 1,409 pages; Q3 354 ingested, 42 accepted, 240 rejected. #253-#255 after the third reset (10% -> 25%); all 35 pre-flighted papers ingested.

**Queue (user, one at a time, 2026-12-13; 17 items: 8 flags + 9 softer calls, 11 changes):** `-1443` +`fine-tuning` (user principle: an empty concept list signals a gap in the tag inventory, so tag the closest concept rather than leave it empty); `-1521` +`evaluation-metrics`; `-1613` +`rlhf-speech`; `-1777` +`multilingual-tts` (benchmark of others' TTS across languages, rule bent for the empty-list principle); `-0919` -`transformer-enc-dec-tts` and `-0930` -`flow-matching` (frozen backbone reused from another paper earns no concept tag); `-2018` level moderate -> low; `-0894` speculative ceiling-effect limitation removed (length one kept); `-0998` release note added (Code ✓ kept); MaskGCT `2409.00750` architecture -> `diffusion` (page + index; concept membership to integration, BACKLOG); `-1086` metadata author "Xinyu Yang" per the paper (pipeline log). Kept as written: `-1242` moderate, `-1596` no `disentanglement`, `-2055` engineering-integration, `-2165` moderate, `-0942` `gan-vocoder` and task VC, `-2150` `gan-vocoder` (authors' own VITS-type model). Usage 88% of the 5-hour
window after #226; #227-#239 continued on 2026-12-13 after the reset (5% -> 87%, #240 run one at a time with a limit check, user); #241-#245 after the second reset (9% -> 33%). All 25 pre-flighted papers ingested. Ingest and metadata health checks pass (`--wiki-dir` the content worktree). Seven `review_flags` (#230, #233, #236, #239, #240, #241; #243 resolved by the main session; queue).

### Session 2026-12-14: pre-flight and ingest of Q3-b66 to Q3-b73 (41 pages), Q3 ingestion complete

**Pre-flight (#256-#280, then Q3-b71 #281-#285, then Q3-b72/b73 #286-#296):** corpus title and author
screen, arXiv twin search (exact title, then title words + first-author surname). DiaMoE-TTS
`interspeech-2026-2447` is the retitled Interspeech version of ingested `2509.22727` (in 4 claim YAMLs,
frozen; adds GRPO results): user decision, recorded with `migrate_peer_reviewed_versions.py`
(`docs/records/2026-12-14-diamoe-tts-peer-reviewed-version.yaml`), ISCA record rejected with
`canonical_id`, page gained the ISCA link and italic note; the script's appended log lines were moved by
hand. Twins recorded as `url_preprint`: `-2764` `2606.20518`, `-2784` `2606.27627`, `-2805` `2606.20532`,
`-3366` `2505.20693` (IN-F5 = "Phir Hera Fairy", same four authors; dates set), and `-2481`, `-2584`,
`-2960` linked to their rejected arXiv duplicates. `2609.34052` is a follow-up to `2603.18359`, not a
duplicate. `2610.00662` "Accepted at IEEE SLT 2026": SLT runs 13-16 December 2026, proceedings not out,
so pending (preprint card + closing sentence). `2610.00735` TASLP running header is the template. My
first notes suggested invalid significance types (empirical-study, resource, system-demo); fixed before
any launch. Standing block `q3_base_1214.md` (infra ee8f286). Usage checked after every paper (user);
stopped at 92% after #279, continued after the reset.

| # | Paper | Significance and concepts | QC notes |
|---|---|---|---|
| 256 | `interspeech-2026-2481` Greek Parler-TTS with deterministic prompts (Athena RC / Bern / NTUA) | low (engineering-integration); 5 slugs incl. `fine-tuning`, `instruction-conditioned-tts` | Agent corrected my note: VITS was dropped before evaluation (not a compared system); audiobook data not redistributable, so not a dataset contribution. |
| 257 | `interspeech-2026-2584` MultiSpeechQA (Stanford / Cohere Labs) | moderate (dataset, evaluation); `spoken-language-model`, `fine-tuning`, `subjective-evaluation`, `evaluation-metrics` | 18 win rates read from figure labels, all checked against the images; warning callout gained the authors' explanation of the low kappa (main session). |
| 258 | `interspeech-2026-2658` Amharic and Afan Oromo SpeechT5 TTS (EAII / Addis Ababa) | low (dataset); `transformer-enc-dec-tts`, `fine-tuning`, `subjective-evaluation` | Two per-language models: no `multilingual-tts`; corpus release only promised. |
| 259 | `interspeech-2026-2730` prosodic and segmental divergence of neural TTS (Tübingen / Tongji) | low (benchmark, evaluation); `evaluation-metrics` | Table 4 rebuilt from the PDF. Queue: only slug is `evaluation-metrics` (kept). |
| 260 | `interspeech-2026-2749` accent-emotion entanglement (Edinburgh) | moderate (evaluation); `evaluation-metrics`, `subjective-evaluation`, `zero-shot-tts`, `emotion-synthesis` | CosyVoice 2 is the unstable system, MaskGCT stable; Table 1 reproduced from ref [6], stated. |
| 261 | `interspeech-2026-2764` FlowEdit (UMD / TU Darmstadt / Smallest AI) | moderate (architectural-novelty, evaluation); `flow-matching`, `subjective-evaluation` | SonoEdit `2601.17086` shares three authors (checked), discussed but not run as a baseline. |
| 262 | `interspeech-2026-2784` HybridCodec (Mila / Concordia / Sapienza / Inria) | moderate (architectural-novelty); `neural-codec`, `autoregressive-codec-tts`, `self-supervised-speech` | Task [codec, SCA] -> [codec, TTS] (metadata + pipeline log). Text's 12.5 Hz SpkSim 97.1 is the code-usage cell; table value 96.2 used (checked). |
| 263 | `interspeech-2026-2805` cross-attention attribution for style-captioned TTS (Smallest.ai) | low (benchmark); `instruction-conditioned-tts`, `flow-matching` | Two paper inconsistencies verified in the PDF (entropy minimum layer 17 vs 18; 'loud' vs 'nasal' strongest energy correlation). |
| 264 | `interspeech-2026-2941` ZipCodec (Xiaomi) | moderate (architectural-novelty); `neural-codec`, `flow-matching`, `zero-shot-tts` | Task [codec] -> [codec, TTS] (metadata + pipeline log). DualCodec linked as `interspeech-2025-0468` (known pair). Agent ran ~45 min. |
| 265 | `interspeech-2026-2942` unified prosody restoration (Sony Group Corporation) | low (architectural-novelty); `prosody-control`, `diffusion-tts`, `subjective-evaluation` | Restores pitch/energy, not duration (agent corrected my note); org set to the corpus spelling 'Sony Group Corporation' (main session). |
| 266 | `interspeech-2026-2944` NaVo anti-cloning audio (Soongsil) | low (architectural-novelty); `zero-shot-tts`, `fine-tuning` | Task [VC, TTS] -> [TTS] (no VC system attacked; metadata + pipeline log). Abstract's 76% DSR is no single table cell, stated. |
| 267 | `interspeech-2026-2960` CAL-MOS (AKCIT / UFG) | low (benchmark); `evaluation-metrics`, `self-supervised-speech`, `fine-tuning` | Adapter variant beats full fine-tuning for 3 of 5 backbones (more than the abstract's 'narrows the gap'); tables rebuilt from the PDF. |
| 268 | `interspeech-2026-3075` robot-voice prosody perception (SFU / UMass Amherst) | low (benchmark); `subjective-evaluation` | Accepted in triage (2026-11-01). 160 Prolific listeners; Matcha-TTS only supplies stimuli. |
| 269 | `interspeech-2026-3079` word-level emotion residual vectors (Hanyang) | low (architectural-novelty); 5 slugs incl. `emotion-synthesis`, `prosody-control` | Main session softened a CI sentence (UTMOS vs FS2+emo intervals overlap only narrowly). Agent ran ~29 min. |
| 270 | `interspeech-2026-3088` ETC-TTS (Hanyang) | low (architectural-novelty); 5 slugs incl. `emotion-synthesis`, `flow-matching` | Flow matching works in style space; ± values are SDs. Agent ran ~40 min. |
| 271 | `interspeech-2026-3366` IN-F5 (AI4Bharat IIT Madras / Saryps Labs) | moderate (benchmark); 5 slugs incl. `multilingual-tts`, `zero-shot-tts` | Retitled 'Phir Hera Fairy' preprint linked. Main session removed a value read off a plot (Tulu median). |
| 272 | `interspeech-2026-kato26_interspeech` Coco-VC demo (SoftBank / Tokyo / Keio) | low (engineering-integration); `voice-conversion`, `streaming-tts`, `self-supervised-speech` | `streaming-tts` added by the main session (80 ms CPU latency; RT-VC precedent). |
| 273 | `interspeech-2026-pine26_interspeech` SGILE / EveryVoice demo (NRC Canada / Edinburgh) | low (engineering-integration); `subjective-evaluation` | Zero-metric demo, framing-plus-infrastructure precedent; companion `interspeech-2026-0446` linked. |
| 274 | `2607.10790` TTS data augmentation for L2 speaking assessment (Cambridge) | low (engineering-integration, benchmark); `zero-shot-tts`, `self-supervised-speech` | OmniVoice off the shelf. Queue: both slugs from frozen components (kept). |
| 275 | `2609.34052` SAE steering of codec speaker traits (USC) | low (benchmark); `neural-codec` | Follow-up to `2603.18359` (not a duplicate), linked. |
| 276 | `2609.34461` CharDuplex (NTU / AI Singapore / UC Berkeley) | moderate (architectural-novelty); `spoken-language-model`, `speech-to-speech`, `rlhf-speech`, `fine-tuning` | LLM-judge scores only (warning). Text says Grok exceeded on four dimensions; Table 1 KC 0.792 > 0.781, stated as cells. |
| 277 | `2609.34524` codec decoder energy on laptop and phone (Kyungpook) | low (benchmark); `neural-codec` | Org from author biographies (page-1 footnote is IEEE template text). Queue: kept (protocol rule extended). |
| 278 | `2609.34648` SEmoEdit (HKUST-GZ) | moderate (architectural-novelty, evaluation); `emotion-synthesis`, `flow-matching`, `subjective-evaluation` | Three frozen backbones incl. IndexTTS2 (my notes said two); headline numbers at τ = 0. dots.tts.edit `2608.02673` kept as ID only (accepted, no page). Agent ran ~22 min. |
| 279 | `2609.36287` InstCharVoice (SCUT / Huya / PolyU) | moderate (architectural-novelty); 4 slugs incl. `instruction-conditioned-tts`, `prosody-control` | Main session corrected 'CIs overlap every baseline' (IMOS vs FireRedTTS3 does not overlap). Agent ran ~32 min. |
| 280 | `2609.36324` LFMD flow-map distillation (MBZUAI) | moderate (architectural-novelty); `flow-matching`, `zero-shot-tts` | Gain over reproduced IMF not uniform, cells stated; no figure assets in the parse. |
| 281 | `2609.36951` dynamic-rate codec boundaries (CUHK-SZ / Amphion / ZJU) | low (benchmark); `neural-codec`, `self-supervised-speech` | FlexiCodec linked as `2510.00981` (the ICLR record is a dedup pointer, by design). |
| 282 | `2609.36974` Repetition, Not Length (BitmanagerAI / lab260 / MTUCI) | moderate (benchmark, evaluation); `evaluation-metrics` | Queue: only slug is `evaluation-metrics` (kept, with #259). |
| 283 | `2609.37007` RVQ-position speculative decoding for Qwen3-TTS (Argmax) | moderate (architectural-novelty); `autoregressive-codec-tts`, `streaming-tts` | Speculative WER lower than AR in all six languages, unexplained by the authors (stated). Agent ran ~45 min. |
| 284 | `2609.37028` RAWD-TTS (lab260 / BitmanagerAI / MTUCI) | moderate (architectural-novelty); `rlhf-speech`, `diffusion-tts`, `zero-shot-tts` | Post-trains OmniVoice; 'MOS' is DistilMOS (predicted); reward-hacking check on the page. |
| 285 | `2609.37818` LoopSLM (Tsinghua / CUHK-SZ / Tencent Hunyuan) | moderate (architectural-novelty); `spoken-language-model`, `fine-tuning` | Text output only (no `speech-to-speech`); response scores from LLM judges. |
| 286 | `2609.38157` EmoRES-TTS (Meta / NTU) | moderate (architectural-novelty); `emotion-synthesis`, `subjective-evaluation` | Training-free; beats CoCoEmo in all four backbone x dataset blocks. |
| 287 | `2609.38440` MGSA zero-shot image-to-speech (JAIST) | low (architectural-novelty); `diffusion-tts`, `zero-shot-tts` | No human listening test. Agent ran ~17 min. |
| 288 | `2609.38658` Tacit-TTS (Dolby) | moderate (architectural-novelty); 4 slugs incl. `diffusion-tts`, `multilingual-tts` | Masked generative T2S tagged diffusion per the MaskGCT decision (2026-12-13). Agent ran ~15 min. |
| 289 | `2610.08834` JoyAI-Voice 2.0 (JD.com) | moderate (architectural-novelty, evaluation); 4 slugs incl. `flow-matching`, `instruction-conditioned-tts` | Text-vs-Table 4 gap on hardest dimension stated. Queue: type (kept). |
| 290 | `2609.32777` DEFINE accent control (Ca' Foscari / SUTD) | low (architectural-novelty); 4 slugs incl. `zero-shot-tts`, `self-supervised-speech` | Main session replaced 'clearly stronger' with the overlapping CIs. Queue: `zero-shot-tts` (kept). Agent ran ~38 min. |
| 291 | `2609.34431` frequency-selective boosting for CFM TTS (IIT Bombay) | low (architectural-novelty); `flow-matching`, `subjective-evaluation` | 16-rater pilot on Matcha-TTS; Table 1 vs Table 2 WER levels unexplained, stated. |
| 292 | `2609.39088` SCIC clause-level prosody instructions (Taobao & Tmall Group of Alibaba) | moderate (architectural-novelty); `prosody-control`, `autoregressive-codec-tts`, `rlhf-speech`, `subjective-evaluation` | No `instruction-conditioned-tts` (categorical inline tags; WordVoice precedent). Same team as `2609.20124`, linked as uncited neighbour. |
| 293 | `2609.40198` SpeechConversationBench (SCBX) | low (evaluation, benchmark); `spoken-language-model`, `speech-to-speech` | Authors' own LEGO tops SHARDED by 0.9 points, stated neutrally. |
| 294 | `2610.00658` Balalaika-Longform (BitmanagerAI / lab260 / MTUCI) | low (dataset); `fine-tuning`, `autoregressive-codec-tts`, `flow-matching` | Agent removed its own 'largest reduction' (a tie at -52.7 pp). |
| 295 | `2610.00662` Silence-the-Mimic (University of Chicago) | low (architectural-novelty); `voice-conversion`, `zero-shot-tts` | Pending SLT 2026 acceptance: preprint card + closing sentence. Task [VC, TTS] kept (three dedicated VC systems attacked). |
| 296 | `2610.00735` articulatory source-filter TTS (IISc / CMU) | moderate (architectural-novelty); 4 slugs incl. `prosody-control`, `disentanglement` | TASLP header is the template. Tables III and VI rebuilt from the PDF; text's 'exceeds HierSpeech++ across all scales' holds for F0 log-MSE only, stated. Queue: `disentanglement` (kept). |

Progress: corpus 1,450 pages; Q3 395 ingested, 0 accepted, 241 rejected. Long agent runs (15-45 min):
#264, #266, #269, #270, #278, #279, #283, #287, #288, #290, #296. Metadata task changes (pipeline log):
`-2784` and `-2941` -> [codec, TTS], `-2944` -> [TTS].

**Queue (user, one at a time, 2026-12-14; 8 items, no page changes):** `-2730` and `2609.36974` keep
`evaluation-metrics` as the closest slug (evaluation-only analysis papers recorded as a gap in the
BACKLOG Tag Schema Audit); `2607.10790` keep both slugs; `2609.34524` keep Kyungpook National University
(author biographies accepted as an affiliation source when page 1 has only template text; protocol
section 4); `2610.08834` keep architectural-novelty; `2609.32777` keep `zero-shot-tts`; `2610.00735`
keep `disentanglement`. Ingest health check passes (`--wiki-dir` the content worktree).

## Manual Verification Queue

Papers where the ingest agent emitted `review_flags` in its INGEST_RESULT signal. Review these
after the session batch is complete: check the paper page and resolve each flag by hand.

| Paper ID | Flag | Agent note |
|----------|------|------------|
| `2106.07447`, `2107.03312` | Organization "Independent Researcher" | HuBERT and SoundStream PDFs carry no affiliation, funding or acknowledgement institution; the rule gives "Independent Researcher" although the authors were at Facebook AI and Google (fairseq code link; google-research demo URL). Recommendation: override to "Facebook AI" and "Google" (one-off for citation-discovery papers, page plus index row). **Resolved 2026-11-24 (user): override, a one-off; the rule stands.** HuBERT "Facebook AI", SoundStream "Google" on page, card and index row; QC passes. |
| `2210.15418`, `2305.18802`, `2212.09748` | `field_significance` boundary | FreeVC high (moderate?): short paper, only the SR ablation. LibriTTS-R high (moderate?): one corpus release, restoration method is prior work. DiT foundational (high?): image-only paper whose weight here rests on speech uptake. Recommendation: keep all three as written. **Resolved 2026-11-24 (user): keep all three.** No change. |
| `2110.13900` | `field_significance` high vs foundational | WavLM extends HuBERT's masked-unit paradigm with a denoising objective; the agent chose high. Recommendation: keep high (HuBERT and wav2vec 2.0 are the paradigm-founding pages). **Resolved 2026-11-24 (user): raised to foundational** (`[!important]`, opening word updated); QC passes. |
| `2106.07447`, `2107.03312`, `2110.13900` | IEEE journal dates | `journal_date` is the Crossref record-creation date (2021-10-26, 2021-11-23, 2022-07-04), an Early Access proxy, not proof. Confirming needs "Date of Publication" read from IEEE Xplore by hand. No quarter impact. **Resolved 2026-11-24 (user): accept the Crossref dates.** No change. |
| `2109.13821`, `2106.09685` | OpenReview forum IDs unverified | `url_peer_reviewed` IDs (`8c50f-DoWAu`, `nZeVKeeFYf9`) written from memory; OpenReview's bot gate blocks scripted checks. Diff-VC's ICLR 2022 venue rests on citing references. Needs a browser check. **Resolved 2026-11-24 (user): both links opened in a browser and correct** (Diff-VC and LoRA, ICLR 2022). No change. |
| `2026.iwslt-1.12` | `related_concepts` empty | Evaluation of four pretrained cross-lingual cloning systems with reused, unvalidated automatic scorers and no human raters; no slug qualifies under the evaluation-paper rules (precedents `2604.11803`, `2606.14004`), so the page will not reach any concept YAML at integration. **Resolved 2026-11-11 (user): add `zero-shot-tts`** (option B over the evaluation-paper rule), **a one-off, not a precedent**: the next benchmark of others' systems is judged under the standing rule. Concept bullet added to Wiki Connections, QC passes. |
| `2606.27380` | `related_concepts` empty | Presentation-coaching survey (accepted in triage); zero-shot cloning (§5.2.2) and tempo/emphasis controls (§5.1.1) are mentioned but not reviewed, so no slug meets the coverage rule. Agent's fallback if a slug is wanted: `zero-shot-tts`. **Resolved 2026-11-11 (user): add `zero-shot-tts`, a one-off, not a precedent** (coverage rule for surveys stands). Concept bullet added, QC passes. |
| `2607.00946` | Workshop notice, venue kept arXiv | First page says "Published at ICML 2026 Workshop on Machine Learning for Audio" (PMLR line is the ICML style default). Treated as a non-archival workshop presentation (`2603.19831` precedent): ingested from arXiv, venue arXiv, no `url_peer_reviewed`; both dates are Q3. **Resolved 2026-11-11 (user): keep as arXiv preprint** (option A); no change. |
| `2026.acl-long.6` | `rlhf-speech` omitted | Generative reward model for full-duplex dialogue, trained with SFT + GRPO (rule-based reward) but never used to train a dialogue model (§Limitations), so the agent left out `rlhf-speech`. Precedent: the sibling reward-model pages WavReward `2505.09558` and SDiaReward `2603.14889` both carry `rlhf-speech`. Recommendation: add it for consistency (reward modelling for speech RL is in the concept's claim graph). **Resolved 2026-11-12 (user): option A, added** (follows the WavReward/SDiaReward precedent: a speech dialogue reward model earns `rlhf-speech` without running RL on a dialogue policy). Concept bullet added, QC passes. |
| `2026.findings-acl.570` | `field_significance` moderate vs high | VoiceStar: PM-RoPE gives an AR codec LM duration control plus length extrapolation (long-form WER 11.91 vs 82.29/52.44 at 40-50 s, Table 5); short-form only on par (Seed-TTS en: baselines ahead on every column). Agent chose moderate. Recommendation: keep moderate (high is reserved for papers whose contribution is clearly ahead on the main benchmarks or field-shaping; the long-form gain is real but rests on one 3-system comparison). **Resolved 2026-11-12 (user): keep moderate.** No change. |
| `2026.findings-acl.740` | `emotion-synthesis` on weak evidence | Self-EmoQ: an RL-trained text LLM plans an emotion label that drives off-the-shelf CosyVoice 2 instruct mode. The synthesized speech is scored only with SpeechBERTScore and PESQ (Table 7); no check that the audio carries the planned emotion and no listening test. Protocol: an unevaluated control does not earn its slug (ZONOS2). Dropping it leaves `related_concepts` empty. Recommendation: keep `emotion-synthesis` (the paper's subject is emotion selection for emotional TTS and the planned-emotion speech is produced and scored end to end; the page's warning states the gap). **Resolved 2026-11-12 (user): keep `emotion-synthesis`.** No change. |
| `2604.06871` | Scope: understanding-only speech-LM efficiency | Training-free token merging (Affinity Pooling) inside Qwen2-Audio and Kimi-Audio; evaluated only on ASR, spoken QA and speech translation with text output, no generated speech. Precedent: FastLongSpeech (input compression for Qwen2-Audio, understanding-only) rejected by the user 2026-07-27 under FAMA/MLC-SLM. Recommendation: reject. Not ingested; the record is already switched to ACL `2026.findings-acl.742` and parsed. **Resolved 2026-11-12 (user): rejected** (status `rejected`, logged in `raw/pipeline_log.md`). |
| `2604.17852` | `field_significance.type` engineering-integration vs architectural-novelty | LLM-Codec adds two LM-facing training objectives (future-token prediction with Medusa heads, memory-bank contrastive semantic alignment, via a Gumbel bridge) to an unchanged AUV codec. The agent chose `engineering-integration` partly because the session prompt wrongly said a new training objective is not `architectural-novelty`; the SKILL.md table says it is. Ablations: either objective alone and any K give the full gain (Tables 3-4). **Resolved 2026-11-13 (user): `architectural-novelty`** (new training objective per the SKILL.md table; level stays moderate). Type, Novelty Assessment opening and Figure 1 (method overview) updated; QC passes. |
| `2604.18159` | `related_concepts` at the 6-slot cap | FreezeEmpath: agent suggests `multilingual-tts` or `autoregressive-codec-tts` could be dropped as secondary. Both meet their rules (zh+en training, VStyle evaluated per language; own trained AR speech-token decoder, as on the LLaMA-Omni 2 page). Recommendation: keep all six. **Resolved 2026-11-13 (user): keep** (recommendation accepted); no change. |
| `2604.22209` | `singing` omitted | UniSonate generates songs from lyrics with evaluated vocal gender/age control (Table 4), but its music evaluation is song-level (SongEval, MMOS, genre/instrument accuracy) with no singing-voice metric. Agent kept `task: [TTS]`, matching the predecessor InstructAudio `2511.18487`. Recommendation: keep without `singing`. **Resolved 2026-11-13 (user): keep** (recommendation accepted); no change. |
| `2605.11098` | `task` codec only, downstream TTS probe | AffectCodec (Shi et al.) trains and evaluates a VALL-E-style AR+NAR TTS on its tokens (Table 4, Appendix E listening test) but frames it as a token probe. Page: `task: [codec]`, `autoregressive-codec-tts` kept, `zero-shot-tts` omitted (the agent's stated reason, avoiding padding, is wrong; the real question is whether a probe TTS earns TTS-side tags). Recommendation: keep as is (the AR codec-LM result is evidence about the codec, which is what `autoregressive-codec-tts` integrates; cloning is not the paper's object). **Resolved 2026-11-13 (user): keep** (recommendation accepted); no change. |
| `2605.24618` | `disentanglement` on frozen FACodec factors | FC-TTS builds on frozen FACodec representations but adds explicit separation mechanisms (cross-conditioned attribute-consistency loss, VQ style bottleneck, timbre-first two-stage decoder), each ablated in Table 5. The rule (explicit mechanism + ablation) is met. `VC` dropped from `task` (no conversion of input speech). Recommendation: keep. **Resolved 2026-11-13 (user): keep** (recommendation accepted); no change. |
| `2606.31947` | `field_significance` low vs moderate | LuxEmo: first expressive Luxembourgish TTS corpus (21 h) with a 20-listener native test, but 4 speakers, weakly supervised emotion labels (38 anger segments), uneven sample counts per system (612 / 53 / 280). Agent chose low. Precedent: single-language datasets/benchmarks sit at low unless uptake potential is clear (PashtoTTS-Bench, NLPAICS). Recommendation: keep low. **Resolved 2026-11-13 (user): keep low.** |
| `2605.30965` | `zero-shot-tts` on an appendix-level speaker prompt | ImmersiveTTS conditions on a WavLM-SV embedding of a speaker prompt (Appendix A) and evaluates speaker similarity on LibriTTS test (SECS, Table 3) and Seed-TTS test-en (S-MOS, Table 6), but never calls itself zero-shot. The rule (own system, prompt-based cloning of unseen speakers, evaluated) is met. Recommendation: keep. **Resolved 2026-11-13 (user): keep.** |
| `2606.00407` | `task: [TTS]` on a no-generation paper | Privacy-preserving prosody SSL encoder (accepted in triage): no speech generated; evaluated only on pitch reconstruction, ToBI prosodic-event probes and speaker ID. No vocabulary task fits; `[TTS]` kept as filter-assigned, as the standing fallback for no-text-input papers does. (The agent's second flag, `architectural-novelty` for a new training objective, follows the 2026-11-13 LLM-Codec decision; not queued.) Recommendation: keep `[TTS]` and note the vocabulary gap. **Resolved 2026-11-13 (user): keep.** |
| `2606.01677` | 6-slot cap: `evaluation-metrics` kept over `zero-shot-tts` | UniVocal: Seed-TTS test-en uses unseen speakers, so `zero-shot-tts` qualifies, but the cloning is inherited from CosyVoice 2; `evaluation-metrics` rests on SCSBench plus a Gemini judge validated against human annotators (rank-consistent, Fleiss' kappa 0.684). Protocol: drop inherited capabilities first at the cap. Recommendation: keep. **Resolved 2026-11-13 (user): keep.** |
| `2607.02633` | Vocabulary gap: pronunciation control | GRAFT: no concept fits per-word pronunciation control (`prosody-control` does not apply). Main session removed the agent's `evaluation-metrics` (D-PER/WS proposed but never validated against human judgment; the listening study is a separate ranking). `zero-shot-tts` omitted (benchmark reference speakers' provenance not stated, so unseen status unverifiable) and `disentanglement` omitted (separation via voice-converted training data, no loss/adversarial mechanism): both per standing rules. Recommendation: no new concept for one paper; note the gap. **Resolved 2026-11-13 (user): no new concept.** |
| `2607.01865` | **Scope: no speech at all** | Codec with adjustable token temporal resolution (SFI layers in DAC): every experiment reconstructs environmental sound (CochlScene); no speech or music test, no listening test, no downstream TTS/speech LM. The narrow tri-domain codec accept requires genuine speech-reconstruction evidence (2026-11-01 precedent), which is absent. The agent wrote the page anyway (the session prompt had dropped the stop rule); page held in the content worktree, **no index row, log or metadata change**. Recommendation: reject (status `rejected`, delete the held page and its figure). **Resolved 2026-11-13 (user): rejected**; page and figure deleted unpublished, logged in `raw/pipeline_log.md`. |
| `2609.04222` | `field_significance.type` engineering-integration vs architectural-novelty | GEPARD: DPO with CFG-generated chosen trajectories and stop-head Bernoulli terms distils two-pass CFG into single-pass weights. Agent chose `engineering-integration` (length-normalized DPO is standard; the new part is the data recipe). Recommendation: keep (a new preference-data recipe on a standard DPO objective is not a new training objective). **Resolved 2026-11-14 (user): keep `engineering-integration`.** No change. |
| `2607.01345` | `field_significance` low vs moderate; `spoken-language-model` omitted | TurnNat: English-only perturbation benchmark with a 3-rater validation subset; the score is never applied to a dialogue system. Best scorer fine-tunes DualTurn (Qwen backbone reading Mimi audio), which meets the letter of the slug rule. Recommendation: keep low, and keep `spoken-language-model` off (DualTurn is used as a turn-timing scorer, not as a speech LM under evaluation). **Resolved 2026-11-14 (user): keep low, no `spoken-language-model`.** User note: this belongs under a turn-taking concept the wiki does not carry yet; revisit with TurnNat, SPEARBench and Phoenix-VAD if the spoken-dialogue scope expansion (`BACKLOG.md` P2) happens. |
| `2607.02214` | `field_significance`; `instruction-conditioned-tts` scope | SpeechCombine: base-model speech pre-training plus instruct-minus-base task arithmetic (Chat Vector style). Agent chose moderate, `engineering-integration` + `conceptual-contribution`. `instruction-conditioned-tts` tagged for evaluated instruction-driven emotion and emphasis generation (GenEmo, emphasis F1, Table 2) through a speech LM. Recommendation: keep both. **Resolved 2026-11-14 (user): keep both.** No change. |
| `2607.04941` | `related_concepts` empty; significance moderate vs low | DuplexChat: 415k h speaker-separated podcast dialogue corpus plus open pipeline; no model trained or evaluated, automatic-only validation on 600 samples. No slug qualifies (`spoken-language-model` needs a trained or evaluated speech LM). Agent chose moderate under the released-at-scale exception (release is URLs plus rebuild code). Recommendation: keep empty (as `2604.11803`), keep moderate. **Resolved 2026-11-14 (user): add `spoken-language-model` (a one-off, not a precedent; the slug rule stands) and move to low.** Concept bullet added, Field Significance rewritten, QC passes. |
| `icml-2026-hgKQemfVbS` | `subjective-evaluation` with no rater description | AgentSteerTTS reports seven MOS variants with confidence intervals (Tables 1-2) but never states raters, pool or protocol. Recommendation: keep (MOS with CIs implies a listening test; the page's warning can note the missing protocol). **Resolved 2026-11-14 (user): keep**; the Limitations line on the missing rater protocol and duplicated DMOS/SMOS columns was already on the page. No change. |
| `2607.16870` | Vocabulary gap: privacy/security attacks; `neural-codec` scope | No task term for attacks on speech-LM inputs; agent used `[SCA]` (VoxPrivacy `iclr-2026-GNo1qMqgPD` has `[SCA, evaluation]`; `2608.10405` will need the same call). `neural-codec` tagged because the speech-LM tokenizers' speaker leakage is what is measured. Recommendation: keep `[SCA]` and `neural-codec`; no new task term for a three-paper cluster. **Resolved 2026-11-14 (user): keep both.** Apply the same `[SCA]` call to `2608.10405`. |
| `2606.12940` | `autoregressive-codec-tts` on a preliminary TTS probe | Self-Guidance (ICML): task `[codec]`; the paper trains its own Qwen2.5 phoneme-to-codec-token TTS on the codec (Table 7), framed as a small preliminary downstream study (mixed: WER 33.03 -> 35.07 at 65,536). Precedent: AffectCodec `2605.11098` kept `autoregressive-codec-tts` for a downstream token probe (user 2026-11-13). Recommendation: keep. **Resolved 2026-11-15 (user): keep.** |
| `2607.09530` | `field_significance` low vs moderate | FreyaTTS: Turkish-only, single-voice integration of known parts (frozen VoxCPM2 AudioVAE2, F5-style DiT, duration head), but with a real 24-rater MOS study (2,566 ratings, CIs) and a broad efficiency comparison; MOS 3.68, second behind XTTS-v2 3.82. The Sarashina precedent (automatic-only) does not strictly apply since humans rated output. Recommendation: keep low (engineering integration, one language, one voice). **Resolved 2026-11-15 (user): keep low.** |
| `2607.09530` | `speaker-adaptation` scope | Tagged for the SFT voice lock: full fine-tuning of a speaker-agnostic multi-speaker prior onto one consented speaker, with F0-consistency and ECAPA evidence. Not few-shot adaptation to new speakers. Recommendation: keep (fine-tuning a multi-speaker model to a target speaker, evaluated, is classic speaker adaptation). **Resolved 2026-11-15 (user): keep.** |
| `2607.19859` | `prosody-control` on a WER-only duration control | StellarTTS: per-phone duration scaling 0.7x-1.3x (§IV.D, Fig. 2) is measured only by WER; nothing checks that the realized speaking rate changes. Protocol: an unevaluated control does not earn its slug (ZONOS2 `2606.24320`). Recommendation: drop `prosody-control` (5 slugs remain). **Resolved 2026-11-15 (user): dropped; slug and concept bullet removed, QC passes.** |
| `2607.19859` | Present as ASRU version? | Page 1 of the arXiv PDF carries the IEEE accepted-manuscript notice ("© 2025 IEEE. Personal use of this material is permitted..."), not a proceedings line; the IEEE Xplore PDF is not retrievable. Ingested as the preprint with `url_peer_reviewed` + italic note. Option: present it as the ASRU version (venue ASRU, `venue_type: conference`, card `ASRU 2025 · 2025 · Conference`, `url` -> DOI, `url_preprint` -> arXiv, no note), extending the ICML camera-ready decision (2026-11-14) to IEEE accepted manuscripts. Recommendation: keep as preprint (the notice marks an accepted manuscript, not the published proceedings version). Also: main session added `autoregressive-codec-tts` (masked codec-token generation, MaskGCT/SoundStorm page precedent; agent had flagged the vocabulary gap). **Resolved 2026-11-15 (user): keep as preprint with link and note; an IEEE accepted-manuscript notice does not make the arXiv PDF the proceedings version (the ICML camera-ready rule is not extended).** |
| `2607.23938` | `field_significance` moderate vs high | Qwen-Audio-3.0-TTS: production system, broad evaluation (Seed-TTS-eval, CV3 16 languages, instruction, long-form, robustness) and an authors-reported first place on the Artificial Analysis arena; but every component is prior work (CosyVoice3 tokenizer, DiffRO, GRPO), no stage is ablated, size/data/weights not reported, and it leads only some columns (e.g. 6 of 16 CV3 languages). Recommendation: keep moderate (high needs a clear lead on the main benchmarks or field-shaping evidence; uptake is not visible yet). **Resolved 2026-11-15 (user): keep moderate.** |
| `2607.24323` | `field_significance.type` | Revisiting Vocos: diagnostic analysis (phase-only prediction worse than joint; Conv1D backbone bottlenecks phase-difference prediction, Conv2D probe with ~400x fewer params). Agent chose `[negative-result, empirical-benchmark]`. `empirical-benchmark` needs evaluation at scale or a new benchmark, which the paper does not introduce (two test sets, one proprietary). Recommendation: `[negative-result]` only (level moderate stays). **Resolved 2026-11-15 (user): `[negative-result]` only; empirical-benchmark removed, QC passes.** |
| `2607.29363` / `2607.27768` | `autoregressive-codec-tts` on AR over continuous latents | Locodec + MP-ELD (ByteDance Seed) runs AR flow-matching generation over the paper's own continuous codec (Locodec, evaluated on reconstruction): agent tagged `autoregressive-codec-tts`. VocalRender runs AR flow-matching over a frozen continuous VAE latent (VoxCPM2 backbone): agent omitted it. Corpus precedent is split (VoxCPM2 `2606.06928` carries it, DiTAR `2502.03930` does not). Recommendation: apply the slug only when the AR model generates tokens of a codec the paper itself trains and evaluates as a codec (keep on `2607.29363`, keep off VocalRender); no backfill. **Resolved 2026-11-15 (user): rule adopted: `autoregressive-codec-tts` for AR over continuous latents only when the paper trains and evaluates that codec itself; Locodec and dots.tts keep it, VocalRender stays without; no backfill. Added to the protocol tagging rules.** |
| `2026.sigdial-1.18` | `streaming-tts` on chunked dispatch to a commercial TTS API | CrossOracle: clause-level flush heuristic plus an async TTS queue in front of ElevenLabs, with TTFB 4.9 vs 6.5 s and RTF 0.107 vs 0.134 against a naive buffer (Table 1). The synthesizer is not the paper's own. The concept already holds system-level latency clusters (migrating end-to-end latency bottlenecks, interaction-aware evaluation). Recommendation: keep `streaming-tts` (the paper implements and measures incremental synthesis dispatch). **Resolved 2026-11-15 (user): keep.** |
| `2608.00545` | `evaluation-metrics` on a listener-checked deviation measure | Voice-control audit (UESTC/Monash; CosyVoice3, VoxCPM2, Fish S2; 5,940 outputs): proposes a paired off-target deviation measure; listening study H1 (10 listeners) shows the off-target changes are audible and H2 shows 86.4% of non-tied judgments favour the candidate the measure prefers; no correlation analysis, authors disclaim perceptual optimality. Rule: proposes AND validates against human judgment (GRAFT removal precedent is the unvalidated case). Recommendation: keep (H2 is a direct human check of the measure's preferences). Level `low` also flagged by the agent: keep low (two authors, three descriptors, English only, non-significant gain over Target-only). **Resolved 2026-11-15 (user): keep `evaluation-metrics`, keep low.** |
| `2608.03021` | `disentanglement` on a separate melody bottleneck | MeloCodec: melody gets its own pre-trained quantized branch (Tokenize-then-Fuse); the ablation against Direct Fusion (Table II) and the pitch-shift test (Table III, SPK-SIM under ±2/±4 semitones) show timbre stays stable. No separation loss, adversarial term or factorization objective. Rule: explicit training mechanism with ablation; implicit by-construction separation does not qualify. Recommendation: drop `disentanglement` (4 slugs remain; `prosody-control` stays for the evaluated pitch manipulation). **Resolved 2026-11-15 (user): keep `disentanglement` (against the recommendation): a separately pre-trained quantized melody stream with an ablation against direct fusion counts as an explicit mechanism. Precedent (user), added to the protocol tagging rules.** |
| `2608.08286` | `subjective-evaluation` on an appendix box plot | ReLMCodec: human MOS on reconstructed speech appears only as an appendix box plot (Figure A5; four systems plus ground truth), no rater count, protocol or numbers. Precedent: AgentSteerTTS `icml-2026-hgKQemfVbS` kept with no rater description (MOS with CIs). Recommendation: keep (a human listening test on system output exists; the page should not cite numbers it cannot trace, and does not). **Resolved 2026-11-15 (user): keep.** |
| `2606.07080` | `field_significance` high; continuous-latent `autoregressive-codec-tts` | dots.tts (Xiaohongshu / SJTU, org from the Contributors section): agent chose high (`[!tip]`): best Seed-TTS-eval averages (WER 2.92, SIM 79.2), 24-language evaluation, released code and weights; comparable open foundation reports CosyVoice 3, Qwen3-TTS and Fish S2 sit at high (VoxCPM2 at moderate). `autoregressive-codec-tts` applied because the AudioVAE is trained and reconstruction-evaluated here (meets the recommended rule for the `2607.29363`/`2607.27768` item). Recommendation: keep high and keep the slug. **Resolved 2026-11-15 (user): keep high; the slug follows the item-8 rule.** |
| `2608.10606` | `field_significance` low vs moderate | ASR-roundtrip masking (NetEase Cloud Music): shows ASR-roundtrip scoring misses listener-perceived reading errors in Chinese news TTS (human 0.8889 vs strict-ASR 0.6121 on Raw); 110-case targeted audit, one primary annotator plus agreement subsets, two TTS systems, Chinese only. Not linked to CN-NewsTTS Bench `2606.24714` (same first author, not cited, separate data). Recommendation: keep low (single-language, narrow audit; PSP/PashtoTTS-Bench/NLPAICS precedents). **Resolved 2026-11-15 (user): raised to moderate (against the recommendation: the negative result challenges a widely used evaluation practice); level and Field Significance opening updated, QC passes. A one-off, not a precedent (user).** |
| `2608.06718` | `field_significance` moderate -> low (main session) | Counterfactual audits of 11 ALM judges (Boston University): automatic, English-only, synthetic stimuli; humans only check item solvability. Agent chose moderate for breadth (11 judges) and the reusable P/O/J diagnostic. Main session set low under the single-language automated-benchmark rule (as for `2608.06409`). Recommendation: keep low; moderate is the alternative if judge breadth counts as uptake potential. **Resolved 2026-11-15 (user): restored to moderate (breadth of 11 judges plus a negative result on a common evaluation practice, consistent with `2608.10606`); level and opening updated, QC passes. A one-off, not a precedent (user).** |
| `2608.11593` | 6-slot cap dropped `subjective-evaluation`; level high | Luna-TTS (VUI Labs): agent kept `diffusion-tts`, `zero-shot-tts`, `streaming-tts`, `multilingual-tts`, `emotion-synthesis`, `rlhf-speech` and dropped `subjective-evaluation` (human N-MOS/E-MOS in Table 13, no rater count; internal arena Elo in Table 14). Protocol: at the cap, drop inherited components first and keep evidence concepts such as `subjective-evaluation`; none of the six is inherited. Level high (`[!tip]`): best on all four Seed-TTS-eval columns (0.73/79.7/1.49/76.8), best on 4 of 7 CV3 columns, no ablations, many baseline rows quoted. Recommendation: swap `multilingual-tts` out for `subjective-evaluation` (multilingual coverage is evaluated but not a contribution), keep high. **Resolved 2026-11-15 (user): keep as is (no `subjective-evaluation`; the human test is minor), keep high.** |
| `2608.11804` | `emotion-synthesis` scope; type boundary | MiDashengLM-Gen (Xiaomi / SJTU; triage-accepted): `emotion-synthesis` rests on CV3-Eval emotion accuracy (Table 6, emotion2vec), but the paper never says which input carries the target emotion. Type `engineering-integration` (LM plus continuous flow-matching head already exists, e.g. DiTAR, uncited). Speech side is TTS-only with no cloning, no human raters. Recommendation: keep both (emotional speech is generated and measured; the open question about the emotion input is stated on the page). **Resolved 2026-11-15 (user): keep both.** |
| `2608.15910` | Organization with no affiliation in the PDF | Only a funding note (UKRI CDT in NLP, University of Edinburgh, Huawei, WASP); the rule gave "Independent Researcher". **Resolved 2026-11-21 (user): "University of Edinburgh"** from the funding note; page, card and index row changed; protocol section 4 now takes the host institution from a funding/acknowledgement note when page 1 has none. |
| `2608.11590` | `field_significance.type` | CookVoice: frame-level expansion of all controls plus condition-switching training; each component has precedent. Agent chose `engineering-integration`. **Resolved 2026-11-21 (user): keep.** |
| `2608.12814` | `related_concepts` empty | FastThaiG2P: the Thai Kokoro-82M fine-tune is measured only by RTF; no slug has evaluated evidence. **Resolved 2026-11-21 (user): keep empty.** |
| `2608.13831` | Uncited Full-Duplex-Bench link (info) | VoiceChat-TTS evaluates on the original benchmark's subsets but cites only v1.5 `2507.23159`; both linked. **Resolved 2026-11-21 (user): keep both.** |
| `2608.15690` | `zero-shot-tts` omitted | VCTK benchmark speakers never stated unseen; training corpus internal (`2606.05367` rule). **Resolved 2026-11-21 (user): keep omitted.** |
| `2608.15690` | `field_significance.type` | Zero-init FiLM + prepended reference latents + split CFG on a T2AV DiT (NAVA precedent). Agent chose `engineering-integration`. **Resolved 2026-11-21 (user): keep.** |
| `2608.15910` | `field_significance.type` | Iterative inversion-based pseudo-labelling on an unchanged Matcha-TTS. Agent chose `architectural-novelty` (new training procedure). **Resolved 2026-11-21 (user): keep.** |
| `2605.30748` | `zero-shot-tts` with incomplete unseen evidence | 375K LibriTTS-R training samples without stated test-subset exclusion, plus unitemized private data; Seed-TTS test-en is not in any listed source. **Resolved 2026-11-21 (user): keep** (unseen status holds on Seed-TTS test-en; the page notes the LibriTTS-R gap). |
| `2608.17492` | `prosody-control` scope | FireRedTTS3: instruction-driven speed/pitch editing measured with RDE, SIM and WER (Table 4). **Resolved 2026-11-21 (user): keep.** |
| `2608.17492` | `field_significance` moderate vs high | Lowest Seed-TTS-eval averages by hundredths, best on InstructTTSEval, but no ablation of RedAE semantic distillation and no human evaluation. **Resolved 2026-11-21 (user): keep moderate.** |
| `2608.16053` | Level; single slug | DuplexGen: zero-training pipeline, automatic-only evaluation, 175-min synthetic corpus; only `speech-to-speech` (constrained decoding does not adapt the duplex model). **Resolved 2026-11-21 (user): moved to low, slugs as is**; level and Field Significance opening updated, QC passes. |
| `2608.05727` | `field_significance` moderate vs high | LILAC: first idempotent-by-construction codec, but single-pass quality only competitive (MUSHRA 51.4 vs DualCodec 74.8) and downstream benefit untested. **Resolved 2026-11-21 (user): keep moderate.** |
| `2608.08638` | 6-slot cap | CuteTTS: dropped `multilingual-tts` and `speaker-adaptation`, kept `self-supervised-speech` and `subjective-evaluation`; main session restored `multilingual` in `conditioning`. **Resolved 2026-11-21 (user): keep as is.** |
| `2608.24168` | `field_significance` moderate vs high | FireRedAudio: broad lead (Seed-TTS avg 1.20, InstructTTSEval, MMAU/MMSU) but SIM below specialized TTS, core design not ablated, no human evaluation. **Resolved 2026-11-21 (user): keep moderate** (consistent with FireRedTTS3). |
| `2608.27848` | `related_concepts` empty | Analysis of human dubbing only, no own S2ST system; `speech-to-speech` fails the human-speech-only rule. **Resolved 2026-11-22 (user): add `speech-to-speech`, a one-off, not a precedent** (the analysis is framed as design input for expressive S2ST); concept bullet added, QC passes. |
| `2608.27848` | `field_significance.type` | Agent chose `empirical-benchmark`; precedent `2512.16832` used `conceptual-contribution`. **Resolved 2026-11-22 (user): `[conceptual-contribution]`.** |
| `2608.28970` | 6-slot cap | LoopTTS: `spoken-language-model` (AudioLLM diagnoser comparison) dropped as the 7th. **Resolved 2026-11-22 (user): keep as is.** |
| `2608.31035` | `field_significance.type` | Study typed `[empirical-benchmark, negative-result]`; the CER-zone gated reward could be `architectural-novelty`. **Resolved 2026-11-22 (user): keep as is.** |
| `2608.31035` | `self-supervised-speech` omitted | WavLM-based reward predictors used as GRPO rewards. **Resolved 2026-11-22 (user): keep it off** (SSL inside off-the-shelf black-box scorers does not count). |
| `2609.01016` | `evaluation-metrics` removed at QC (info) | Region-aware code-switching metrics never validated against human judgment (GRAFT rule). **Resolved 2026-11-22 (user): restored `evaluation-metrics`, a one-off, not a precedent** (the paper also reports UTMOS diverging from human MOS on code-switched speech); slug and bullet restored, QC passes. |
| `2609.01723` | `speaker-adaptation`; vocabulary gap | Membership inference on TTS the authors fine-tuned themselves; no task/type term for privacy attacks. **Resolved 2026-11-22 (user): keep tags; vocabulary gap added to `BACKLOG.md`** (with `2607.16870`, `2608.10405`). |
| `2606.02739` | `spoken-language-model` omitted | EntangleCodec: LLM on the tokens evaluated on mixed-domain MMAU/MMAR, no speech QA in training. **Resolved 2026-11-22 (user): keep it off.** |
| `2609.03502` | `field_significance` low vs moderate | Thai fixed-voice TTS: automatic-only but bilingual, released eval suite. **Resolved 2026-11-22 (user): keep low.** |
| `2609.03992` | `field_significance` type/level | Text-Audiobox: `engineering-integration`, moderate. **Resolved 2026-11-22 (user): moderate, add `architectural-novelty`**; architecture figure (paper Figure 1) embedded in Method, QC passes. |
| `2605.29948` | 6-slot cap | HoliTok: dropped `flow-matching` and `multilingual-tts`, kept `instruction-conditioned-tts`. **Resolved 2026-11-22 (user): swap in `flow-matching` for `instruction-conditioned-tts`** (the paper trains the flow-matching head); bullet replaced, `instruction-conditioned` stays in `conditioning`, QC passes. |
| (convention) | Script-to-dialogue task tag | `[TTS, SCA]` vs `[TTS]` split across six dialogue-synthesis pages. **Resolved 2026-11-22 (user): `[TTS]` only, aligned now**: ZipVoice-Dialog `2507.09318`, DuplexGen `2608.16053`, KABURI-TTS `2609.07200` retagged on page and index row; rule added to protocol section 6. |
| `2609.08936` | Organization | AuK: no affiliation on page 1 or in the contributions/acknowledgements; the release links (`github.com/Tencent-Hunyuan/AuK`, `huggingface.co/tencent/AuK`) are the only evidence. The rule gives "Independent Researcher"; written provisionally as "Tencent Hunyuan" (page, card, index row). Recommendation: keep "Tencent Hunyuan" as a one-off (HuBERT/SoundStream 2026-11-24). **Resolved 2026-11-25 (user): "Tencent Hunyuan / Shanghai Jiao Tong University / Shanghai Innovation Institute"**, confirmed from the three header logos on page 1 (image-only, invisible to text extraction); page, card and index row updated, QC passes. Lesson for the protocol: with no text affiliation, render page 1 and check for logos before applying the "Independent Researcher" rule. |
| `2609.08936` | `field_significance` | AuK high, `[engineering-integration, architectural-novelty]`: mostly assembled from cited methods, with task-routed DMD, ordinal listwise flow-DPO and a constrained speaker reward as new parts; best average Seed-TTS-Eval WER/SIM among compared systems, no human listening test. Recommendation: keep high. **Resolved 2026-11-25 (user): keep high.** No change. |
| `2609.08956` | `instruction-conditioned-tts` omitted | TASTE2 is evaluated on explicit VStyle style instructions (41 items, three raters, mostly weak control); the slug excludes SCA dialogue instruction-following. Recommendation: keep it off. **Resolved 2026-11-25 (user): keep it off.** No change. |
| `2609.09677` | `streaming-tts` on a non-generative module | X2-NativeCursor tracks text progress inside frozen streaming TTS models and is evaluated only in incremental-text streaming TTS; it never synthesizes speech. Recommendation: keep (its whole evaluation is a streaming-TTS capability). **Resolved 2026-11-25 (user): keep.** No change. |
| `2609.09866` | `flow-matching` slug; level | UniStream trains with an OT-CFM regularizer that is removed at inference (not in `architecture`); level low (about even with EnCodec at 12 kbps, behind Opus on speech, no listening test). Recommendation: drop `flow-matching` (the concept is about flow-matching generation, not a training-only auxiliary loss); keep low. **Resolved 2026-11-25 (user): `flow-matching` dropped (slug and concept bullet), level kept low**; QC passes. |
| `2609.09947` | Scope (agent wrote despite stop rule) | SpeechAnnotator: annotation pipeline plus annotation benchmark for controllable-TTS data; no TTS trained or evaluated; filter accept at 0.76 with no triage note. Nearest precedent `2510.03111` (TTS dataset preprocessing evaluation, `[TTS, evaluation]`). Recommendation: keep (data infrastructure for TTS, like `2510.03111`); `spoken-language-model` as the only slug. **Resolved 2026-11-25 (user): keep** (TTS data infrastructure, `2510.03111` precedent). No change. |
| `2609.10765` | `field_significance` low vs moderate | French full-duplex benchmark: automatic-only, French-only, 37-150 samples per task, two systems plus cascades; adds human-human reference values and an English-FDB comparison. Recommendation: keep low. **Resolved 2026-11-25 (user): keep low.** No change. |
| `2609.11545` | `related_concepts` empty | Complex-text robustness evaluation of three released multilingual TTS systems on four languages, new Text Risk Score (unvalidated), no human raters. The False Resonance carve-out (`2604.26347`: a paper that evaluates how to measure a concept on that concept's system output earns it) could give `multilingual-tts`. Recommendation: add `multilingual-tts` under the carve-out (it measures multilingual TTS output with a new protocol). **Resolved 2026-11-25 (user): added `multilingual-tts`** under the False Resonance carve-out; slug and concept bullet added, QC passes. |
| `2609.11725` | Vocabulary gap (architecture) | No controlled architecture term for neural controlled differential equations; frontmatter uses the StyleTTS 2 host tags (`transformer-enc-dec, diffusion, GAN, hybrid`), prose names the CDE. Recommendation: keep as written; add the gap to `BACKLOG.md` with the privacy/security vocabulary item. **Resolved 2026-11-25 (user): keep as written; gap added to `BACKLOG.md`.** |
| `2607.05276` | Scope (agent wrote and flagged) | ProPS generates speaker-embedding (x-vector) distributions from natural-language descriptions for voice design; no speech is synthesized or evaluated. Filter-accepted as `task: [TTS]`. Recommendation: keep (voice-design conditioning component for TTS/VC, like a speaker-prompt module), `instruction-conditioned-tts` as the only slug; alternative is to reject and delete the page. **Resolved 2026-11-25 (user): keep.** No change. |
| `2609.12432` | `architectural-novelty` omitted | VoxTubeS: a speaker-consistency objective for BigVGAN (one sentence, confounded with the HiFi-GAN to BigVGAN swap, no ablation) and negative-CFG TTS anonymization (reuse of CFG). Recommendation: keep it off (`dataset-contribution`, `empirical-benchmark`). **Resolved 2026-11-25 (user): keep it off.** No change. |
| `2609.12945` | `spoken-language-model` borderline | StepAudio 3 Gen: the slug rests on the RVQ Adaptor ablation (ASR, MMAU, speech translation, SpeechMMLU on the pretrained backbone), not on a released understanding or dialogue system. Recommendation: keep (the backbone consumes external speech and is evaluated on it). **Resolved 2026-11-25 (user): keep.** No change. |
| `2609.13045` | `field_significance` type | Kraken: `engineering-integration` vs `architectural-novelty`; own quantizer, Autowave-X vocoder and dual-path conditioning, each adapting a close precedent. Recommendation: keep `engineering-integration`, `empirical-benchmark`. **Resolved 2026-11-25 (user): keep.** No change. |
| `2609.14231`, `2609.14740` | `subjective-evaluation` with undescribed raters | NVV-aware DiTAR: official challenge "subjective listening" (2.997 ± 0.070), raters not described; CoT-TTS system: "human subjective scores" (N-MOS, S-MOS, C2I-SC, I2T-MOS), no count. Recommendation: keep on both (the rule asks whether humans rated system output). **Resolved 2026-11-26 (user): keep.** No change. |
| `2609.14740` | `autoregressive-codec-tts` with unnamed tokenizer | The official baseline LM autoregresses over discrete global and semantic speech tokens (Figure 2); tokenizer not named (BiCodec-like, not stated). Recommendation: keep the slug, `codec_used` stays "not reported". **Resolved 2026-11-26 (user): keep.** No change. |
| `2609.13792` | Author-name order | Metadata `authors` has "Toda Tomoki" (as fetched); the PDF and the page use "Tomoki Toda". Recommendation: leave metadata as fetched (source field, invariant 1). **Resolved 2026-11-26 (user): leave as is.** No change. |
| `2609.14817` | `evaluation-metrics` validation | DunDun: native-listener A/B study confirms direction (15 of 19 untied pairs, p = 0.019), per-trial metric-human agreement unresolved (AUROC 0.612, CI includes chance; reported by the authors as a negative result). Recommendation: keep. **Resolved 2026-11-26 (user): keep.** No change. |
| `2606.10581` | `field_significance` type | ParaBridge: on-policy self-distillation, which the paper presents as an instance of existing recipes (GKD, OPSD, X-OPD) applied to paralinguistic dialogue. Recommendation: `engineering-integration`. **Resolved 2026-11-26 (user): keep `architectural-novelty`.** No change. |
| `2609.13413` | `speech-to-speech` as the only slug | CVSS-X: S2ST corpus scored with ASR-BLEU, UTMOS and speaker similarity; no S2ST model trained or evaluated on it. Recommendation: keep. **Resolved 2026-11-26 (user): keep.** No change. Follow-up: datasets/benchmarks catalogue idea added to `BACKLOG.md`. |
| `2609.16514` | `flow-matching` on a retrospective | The Evolving Bottleneck: argues for the flow-matching renderer but only restates earlier CosyVoice results. Recommendation: drop (discusses, does not perform). **Resolved 2026-11-26 (user): keep.** No change. |
| `2306.06546` | `field_significance` high vs foundational | DAC: a refined RVQ-GAN recipe (multi-band STFT discriminator, projected codebooks, quantizer dropout) on the SoundStream/EnCodec family; foundational would rest on later uptake as a tokenizer and baseline. Recommendation: keep high (Grad-TTS position). **Resolved 2026-11-27 (user): keep high.** No change. |
| `2309.03199` | `field_significance` high vs foundational | Matcha-TTS: OT-CFM with a new U-Net decoder on the Grad-TTS encoder, single-speaker LJ Speech evidence; later used as a backbone. Recommendation: keep high (Voicebox is the foundational flow-matching TTS page). **Resolved 2026-11-27 (user): keep high.** No change. |
| `2405.00233` | `self-supervised-speech` for a general-audio SSL encoder | SemantiCodec's semantic tokens come from a frozen AudioMAE (self-supervised on AudioSet, not a speech model); the rule says "a self-supervised speech model". ALMTokenizer carries the slug via wav2vec 2.0, not via BEATs alone. Recommendation: remove. **Resolved 2026-11-27 (user): removed** (slug and concept bullet); health check passes. |
| `2409.09305` | `field_significance` high vs moderate (resolved 2026-11-29: user kept high, type changed to [engineering-integration, evaluation-contribution]) | UTMOSv2: VoiceMOS Challenge 2024 Track 1 system (first on 7 of 16 metrics, second on 9), spectrogram (image-classifier backbone) plus wav2vec 2.0 fusion with ablations (Tables 2-4), open source. Agent chose high with type [architectural-novelty, evaluation-contribution]; on the paper alone it is a challenge-system description, and the case for high rests on later uptake the page cannot cite. Also check the type: architectural-novelty vs engineering-integration. |
| `2609.21683` | `emotion-synthesis` without a test of emotion in the generated speech (resolved 2026-11-29: user kept it; the context-fit preference counts as indirect evidence) | ReACT-TTS: the planner's emotion embedding conditions Grad-TTS; only WER/SIM and a context-appropriateness preference are measured. |
| `2609.24163` | `spoken-language-model` omitted (resolved 2026-11-29: user left it off) | The LALM only re-listens to its own generated draft; the own-output rule excludes it. |
| `2609.24275` | `field_significance` type and level (resolved 2026-11-29: user kept `engineering-integration`, level moderate -> low) | Data-selection method; no type fits cleanly. |
| `2609.04455` | User-requested review at triage (resolved 2026-11-29: level moderate -> low) | Brain2Speech-Net: single participant, frozen VITS backbone, `architecture: [hybrid]`. |
| `2410.03751`, `2025.acl-long.682` | Duplicate pages for one survey (resolved 2026-11-29: user kept the ACL page; pages merged, claim YAMLs left to integration via `BACKLOG.md`) | Found while linking from StreamTN. |
| `2408.17175` | `field_significance` high vs moderate (resolved 2026-11-29: user kept high, type architectural-novelty unchanged) | X-Codec (AAAI 2025): semantic SSL features injected before RVQ plus a semantic reconstruction loss, so semantics reach every RVQ layer; zero-shot VALL-E WER 7.70 to 4.07 against a matched acoustic codec (Table 1), plus music/sound and ARCH results. Agent chose high [architectural-novelty]; the boundary is whether this is a step beyond SpeechTokenizer's first-layer semantic distillation or a refinement. Automatic metrics only, no listening test. |
| `2609.28974` | `subjective-evaluation` on a footnote listening test (resolved 2026-11-30: user kept) | 12 raters, 96 clips, informal; the page states the limits. |
| `2609.30416` | `streaming-tts` without speech-side latency (resolved 2026-11-30: user removed) | Latency measured only on translation emissions. |
| `2609.30975` | `task` empty for a resynthesis-probing study (resolved 2026-11-30: user set `[TTS, VC]`) | Precedent `2601.19786` (`TTS, VC`); page and index row updated. |
| `2609.30983` | `zero-shot-tts` on incidental cloning (resolved 2026-11-30: user removed) | The paper studies detection evidence, never frames zero-shot cloning. |
| `2609.31588` | `field_significance.type` architectural-novelty vs engineering-integration (resolved 2026-11-30: user chose engineering-integration) | Figure removed with the type change (SKILL.md: figures only for architectural-novelty). |
| `2606.05739` | `evaluation-metrics` without a new metric (resolved 2026-11-30: user kept) | Validates embedding speaker similarity against human judgments. |
| `2606.06743` | `self-supervised-speech` for a training-only SSL teacher (resolved 2026-11-30: user removed) | Protocol: training-only components do not earn their slug. |
| `2606.09050` | `zero-shot-tts` and `streaming-tts` on a VC system (resolved 2026-11-30: user kept both) | MeanVC `2510.08392` precedent; excluding VC from TTS slugs would be a corpus-wide rule change. |
| `2606.09717` | `prosody-control` and `instruction-conditioned-tts` on prompting an off-the-shelf TTS (resolved 2026-11-30: user kept `prosody-control` only) | The controlled prosody manipulation is the study's method; instructions are the means. |
| `2606.10317` | `field_significance.type` architectural-novelty vs engineering-integration (resolved 2026-11-30: user kept architectural-novelty) | GMM mixture of affine transforms in SSL space generalises LinearVC. |
| `2606.12902` | `prosody-control` on unablated rule-based control (resolved 2026-11-30: user removed) | Only evidence is a system-level rating where OpenS2S scores higher. |
| `2606.13121` | `autoregressive-codec-tts` when DPO acts on the text stream (resolved 2026-11-30: user removed) | Evidence is about S2ST fluency and preference training. |
| `2606.15266` | `self-supervised-speech` only in the metric's detector (resolved 2026-12-01: user removed) | XLS-R features feed the Syl-BiLSTM stress detector, not the S2ST system. |
| `2606.15267` | `prosody-control` for cloning-oriented prosody tokens; `zero-shot-tts` without "unseen" wording (resolved 2026-12-01: user kept both) | Test speakers come from corpora outside training. |
| `2606.18072` | `gan-vocoder` on a whole-stage ablation; level (resolved 2026-12-01: user kept the tag, level moderate -> low) | Quality below the baseline on every metric. |
| `2606.18485` | `field_significance` level (resolved 2026-12-01: user moderate -> low) | Thin evidence: 20 passages, automatic metrics, no ablation. |
| `2606.19792` | `field_significance` level for a negative result (resolved 2026-12-01: user kept low) | Narrow single-architecture study. |
| `2606.20218` | `disentanglement` via training-only speaker anonymization (resolved 2026-12-01: user kept) | Ablated against two other perturbations. |
| `2606.20266` | `field_significance.type` architectural-novelty vs engineering-integration (resolved 2026-12-01: user kept architectural-novelty) | New conditioning path from off-the-shelf parts. |
| `2606.21893` | `disentanglement` with reconstruction-only ablation evidence (resolved 2026-12-01: user kept) | Explicit augmentation mechanism and loss. |
| `2606.21970` | `field_significance` level (resolved 2026-12-01: user kept low) | Free-run lip sync near random; UTMOS drop. |
| `2606.23176` | `field_significance.type` engineering-integration vs architectural-novelty (resolved 2026-12-01: user kept engineering-integration) | Unchanged Matcha-TTS with dual-injected control embeddings. |
| `2606.24648` | `evaluation-metrics` on a judge benchmark built on human speech (resolved 2026-12-02: user kept, a benchmark of automatic judges) | No synthetic speech evaluated. |
| `2606.25403` | `multilingual-tts` with unstated test language (resolved 2026-12-02: user kept, cross-lingual framing) | Trained on five Indic languages plus English. |
| `2607.00363` | `disentanglement` for an ablated data-augmentation mechanism (resolved 2026-12-02: user added) | Data-guidance against timbre leakage, Table 1. |
| `2607.01965` | `related_concepts` empty (resolved 2026-12-02: user added `evaluation-metrics`) | Phonological audit calibrated on human productions. |
| `2607.04195` .. `interspeech-2026-0887` | 24 flags, session 2026-12-07/12 | All resolved 2026-12-07 and 2026-12-12 (user, one at a time); see that session log entry. 3 page changes (`2607.14310` task, `2607.19033` author, `2608.00011` level) plus the text front-end BACKLOG item. |
| `interspeech-2026-1242` | `field_significance` low vs moderate | TC-DBI: small WER gains on one reproduced backbone; transferability of the training-free confidence signal not shown. Agent chose moderate. |
| `interspeech-2026-1443` | `related_concepts` empty | Zero-metric process paper (user: ingest at low); no slug earned (precedent `2026.iwslt-1.12`). |
| `interspeech-2026-1521` | `evaluation-metrics` omitted | Existing predictors (UTMOS, emotion2vec, Gemini judge) tested zero-shot against the new ratings; no new metric. |
| `interspeech-2026-1596` | `disentanglement` omitted | CondAug is an ablated mechanism framed as improving disentanglement, but the evidence is only small CER/SECS changes. |
| `interspeech-2026-1613` | `rlhf-speech` omitted | Framed as preference optimization against Emo-DPO/EMORL/EASPO, but trained only with conditional denoising losses on reordered same-text pairs. |
| `interspeech-2026-1777` | `related_concepts` empty | Benchmark of public checkpoints with predicted MOS only; no slug earned (precedent `2026.iwslt-1.12`). |
| `interspeech-2026-2055` | `field_significance` type | Rule-based input representation on an unchanged backbone fits neither architectural-novelty nor engineering-integration cleanly; no text-front-end slug. |
| `interspeech-2026-2165` | `field_significance` low vs moderate | First noise-correlation watermark for TTS, but evidence is two small tables plus plot readings and no quality metric. |
| `interspeech-2026-1242` .. `interspeech-2026-2165` | 8 flags, session 2026-12-12/13 | All resolved 2026-12-13 (user, one at a time) with 9 softer calls; see that session log entry. 11 changes. |

| `interspeech-2026-2730`, `2609.36974` | `related_concepts` only `evaluation-metrics` | Evaluation-only analyses without listener validation (resolved 2026-12-14: user kept as closest slug; gap noted for the Tag Schema Audit). |
| `2607.10790` | Both slugs from frozen components | OmniVoice cloning and frozen HuBERT grader (resolved 2026-12-14: user kept both). |
| `2609.34524` | Organization from author biographies | Page-1 footnote is IEEE template text (resolved 2026-12-14: user kept Kyungpook National University). |
| `2610.08834` | `field_significance` type | Architectural-novelty vs engineering-integration (resolved 2026-12-14: user kept). |
| `2609.32777` | `zero-shot-tts` with unconfirmed unseen speakers | Studio prompt timbres also used as VC targets in training pairs (resolved 2026-12-14: user kept). |
| `2610.00735` | `disentanglement` without ablation of the separation | Explicit source/filter factorization measured in Tables VI-VII (resolved 2026-12-14: user kept). |

---

## Progress

Count by canonical `published_date` (the protocol's selection basis), not `year`/`month`:

```bash
.venv/bin/python3 -c "
import json, glob
from collections import Counter
c = Counter()
for path in glob.glob('raw/metadata/*.json'):
    m = json.load(open(path))
    if '2026-07-01' <= str(m.get('published_date') or '') <= '2026-09-30':
        c[m['status']] += 1
print(f\"Ingested: {c['ingested']} | Remaining: {c['accepted']} | Rejected: {c['rejected']}\")
"
```

---

## Commit / Push Workflow

See `docs/ingest-protocol.md` (section 9, Session close) for the commit, push, merge and
site-bump sequence and the worktree notes.
