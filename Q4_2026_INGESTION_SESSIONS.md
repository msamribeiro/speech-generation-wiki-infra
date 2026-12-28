# Q4 2026 Ingest Session

**Date:** 2026-12-16
**Goal:** Ingest all accepted Q4 2026 (October to December 2026) papers into the wiki.

Bootstrapped from `docs/records/2026-12-16-q3-2026-ingestion-sessions.md`, which holds the full
session-by-session Q3 2026 log (sweep closed 2026-12-14, quarter close 2026-12-16). This file carries
forward the scope precedents and gaps without the historical narrative. The procedure (cadence,
per-paper cleanup and QC, quarter close, commit workflow) is canonical in `docs/ingest-protocol.md`.

---

## Scope

By canonical `published_date` (2026-10-01 to 2026-12-31) as of 2026-12-16:

| Month | Accepted | Ingested | Rejected | Total |
|-------|----------|----------|----------|-------|
| October 2026 | 20 | 13 | 1 | 34 |
| November 2026 | 4 | 1 | 0 | 5 |
| December 2026 | 0 | 0 | 0 | 0 |
| **Total** | **24** | **14** | **1** | **39** |

The 14 ingested pages are Q3 arXiv pages moved here by the 2026-12-16 Q3 venue check (13 EMNLP 2026,
dated 2026-10-24; TokenMapper `2609.12563`, AACL-IJCNLP 2026 Findings, dated 2026-11-06). Most of the 24
accepted records are arXiv papers whose canonical date is an October or November conference date set at
pre-flight (COLM `2609.18677` 2026-10-06, ACM MM 2026 and others); DuraS2ST `2609.33742` is switched to
its EMNLP 2026 ACL Anthology version (`2026.emnlp-main.1525`) and awaits re-parse. 23 of 24 are parsed.

**Fetch window (user decision 2026-12-17):** the Q4 catch-up fetch runs through **2026-12-15**.
Papers dated 2026-12-16 to 2026-12-31 are fetched by a final top-up at the quarter close in January.

**Fetch coverage gaps (pre-flight):** Q4 is far from fully fetched; the quarter is still running.

- **arXiv:** fetched only through 2026-09-30 (the 2026-11-07 top-up). 2026-10-01 to 2026-12-15 need a
  cs.SD/eess.AS (`scripts/fetch/arxiv.py`) and cs.CL (`scripts/fetch/arxiv_oai.py`) top-up, then filter,
  review queue, downloads and parse. Expect most of Q4's volume here.
- **EMNLP 2026** (Budapest, October 24-29) and **IJCNLP-AACL 2026** (Hengqin, November 6-10):
  **fetched 2026-12-17** (`acl.py --events emnlp-2026 ijcnlp-2026`, main, Findings, industry, demos and
  co-located workshops; dated 2026-10-24 and 2026-11-06, workshops by their Anthology month). 69 new
  records, 6 of them duplicates found by the author screen, so **63 pending filter**. 39 of them are
  hand-triaged keyword misses (`docs/records/2026-12-17-emnlp-ijcnlp-aacl-2026-keyword-misses.txt`):
  the keyword filter passes only 66 of 7,749 papers on these general-NLP venues and drops clearly
  in-scope work (BACKLOG item). 14 frozen pages gained the proceedings link and note
  (`docs/records/2026-12-17-emnlp-ijcnlp-aacl-2026-venue-links.yaml`).
- **IEEE SLT 2026** (December 13-16), **ISCSLP, APSIPA ASC, NCMMSC 2026**: no fetcher and proceedings not
  yet on Crossref as of 2026-12-16. 19 Q3 pages carry acceptances to these venues and stay in Q3
  (user decision 2026-12-16; see `docs/records/2026-12-16-q3-venue-check.yaml`).
- **NeurIPS 2026** (December): OpenReview bot gate; use `openreview.py --from-file` on browser-saved
  pages (never automate around the gate).
- **ICASSP, ASRU:** no fetcher (`BACKLOG.md`, Infrastructure). ICASSP 2027 is Q2 2027 in any case.

---

## Next Session — Resume Here

**2026-12-28 (latest, wrap-up): #196-#225 ingested (30 papers, batches 44-49); corpus 1,708 pages; Q4 259 ingested, 0 accepted: every accepted Q4 record is ingested and nothing is pre-flighted. The 20-row verification queue is resolved (five grouped decisions, no page edits). `fine-tuning` added to the allowed `related_concepts` list (ingest, lightweight-ingest and review skills, with a usage rule in the ingest skill). Next: quarter close (closing arXiv re-fetch after 2026-12-31, then pre-flight and ingest any new accepts), then the concept and tag gate (BACKLOG "Candidate Concepts and Tags", including continuous-latent AR, `turn-taking`, low-resource language) before the Q4 integration manifest freeze. Weekly usage 24% (resets 2027-01-03 05:00).**

**2026-12-28 closeout checkpoint.** Q3 content `a797b3c` includes Q4 batches through #195. The catalog has 1,678 pages. Q4 has 229 ingested and 30 accepted and parsed. Resume at #196. Preserve the four late Q3 records in the corrective queue. The Q3 cutoff remains September 30.

**2026-12-26 (wrap-up): batches 32-37 (31 pre-flighted papers, #134-#164) and #165 CaDiS `2611.38447` (pre-flighted and ingested singly) are ingested; corpus 1,648 pages; Q4 199 ingested, 60 accepted, none pre-flighted. The 15-row verification queue is resolved (four page edits; continuous-latent autoregressive TTS added to BACKLOG "Candidate Concepts and Tags"; two rules added to the protocol and standing block: SSL weight initialization alone does not earn `self-supervised-speech`, and promised-only datasets rate at most `moderate`). Queue: `ingest_queue.py --from 2026-10-01 --to 2026-12-31`. Later on 2026-12-26: all 60 pre-flighted (batches 38-49, #166-#225; see "Pre-flighted queue: batches 38-49"); SOFT `2612.25816` accepted by the user (text-reply note on the page). Next: ingest from #166 S3-S2ST `2610.36777`, one at a time. **2026-12-27 (wrap-up): #166-#195 ingested (30 papers, batches 38-43); corpus 1,678; Q4 229 ingested, 30 accepted. The 19-row verification queue is resolved (one page edit: R2Sing lost `evaluation-metrics`). Next: ingest #196 Irodori-TTS v5 `2612.20156` onwards (pre-flight "Technical report" notes mean the card stays `arXiv · 2026 · Preprint`) (batches 44-49, see "Pre-flighted queue: batches 38-49"), one at a time. Weekly usage 13% (resets 2027-01-03 05:00). Site bumped to content ccd09d1 (site f463bf9), deploy verified.** Weekly usage ended at 91% (limit raised to 95% for this session; resets 2026-12-27 05:00).**

Earlier 2026-12-26 resume line: batches 32-37 pre-flighted (31 papers, #134-#164; see "Pre-flighted queue: batches 32-37"), including a second Q3 late addition, Text Judges `2612.28076` (arXiv 2026-08-27; NLPCC acceptance unverifiable). Queue: `ingest_queue.py --from 2026-10-01 --to 2026-12-31 --extra 2609.26255 2612.28076`. Next: ingest from #134 SceneTTS-Bench `2609.26255`, one at a time; weekly usage was 80% at pre-flight (stop at 85%, resets 2026-12-27 05:00). After this slice, 62 accepted papers remain un-pre-flighted.

**2026-12-24: batches 26-31 pre-flighted (30 papers, #104-#133; see "Pre-flighted queue: batches 26-31"). #104-#108 (batch 26) ingested 2026-12-24/25. 2026-12-25: #109-#113 (batch 27) ingested. #114-#118 (batch 28) ingested. #119-#123 (batch 29) ingested. #124-#128 (batch 30) ingested. #129-#133 (batch 31) ingested; the pre-flighted queue is empty. 2026-12-26: arXiv top-up under the new fetch-coverage rules (23 more accepted and parsed). Next: pre-flight the remaining 92 accepted papers (91 Q4 plus Q3 late addition `2609.26255`; all parsed, none pre-flighted), then ingest. At pre-flight, confirm scope for `2612.38256` Agreeing on Allocation (vs rejected `2610.20471`), `2612.25816` SOFT (speech output?) and `2612.39974` SpeechReader (audio evaluated?); the Duplex-Qwen3-4B `2612.28729` page must state that no speech is generated or evaluated (scope exception).**

**2026-12-24 (later): all 40 pre-flighted papers ingested (#64-#103; batches 18-25). Corpus 1,586 pages; Q4 at 139 ingested and 99 accepted. Last ingested: `2611.02602`. No papers are pre-flighted. Next: pre-flight from queue position 1 of `ingest_queue.py --from 2026-10-01 --to 2026-12-31` (currently `2611.04282` TTSonic, then `2611.04511`, accepted at WIFS 2026: check the venue). Verification queue resolved (23 items). New rule (user): ingest never adds a concept slug or task term; candidates go to BACKLOG "Candidate Concepts and Tags" (now `turn-taking`, `speech-editing`, plus older pointers) and are decided at the gate before the Q4 integration manifest freeze (`docs/integration-protocol.md` §2). Cadence: one paper at a time, foreground agent, per-paper cleanup/QC/numchk and commits, batch summaries every 4-5 papers, about 2% of the 5-hour window per paper. Merged to main at this wrap-up.**

**2026-12-23: batches 12-17 pre-flighted and all 30 ingested (#34-#63). Q4 at 99 ingested and 139 accepted; corpus 1,546 pages. Then batches 18-19 pre-flighted (10 papers, #64-#73; see "Pre-flighted queue: batches 18-19"). 2026-12-24: verification queue resolved (8 items; 2 page edits: `2610.29150` regained `self-supervised-speech`, `2026.emnlp-main.202` gained `instruction-conditioned-tts` and a Parler-TTS link). Next: ingest from `2026.emnlp-main.2618` (DuplexGen). Merged to main at the 2026-12-24 wrap-up. Later on 2026-12-24: batches 20-23 pre-flighted (20 papers, #74-#93; see "Pre-flighted queue: batches 20-23"), 30 papers now ready (#64-#93).**

**2026-12-21: all pre-flighted papers done: batches 6-11 (30), reserves R1-R2 and #31-#33 ingested; verification queue resolved. Next: pre-flight from `2610.22960` (DriftTTS one-stage; a different system from the ingested DriftTTS `2610.03390`). Merged to main at the 2026-12-21 wrap-up.** Earlier the same day: all 25 papers of batches 1-5 done (24 ingested; `2607.10162` rejected on scope); verification queue resolved. Fetch (to 2026-12-15), dedup, filter, review queue, venue pre-flight
and downloads are done: 225 accepted Q4 records plus 4 late additions re-dated into closed quarters
(ingest them in this sweep; see "Pre-flight venue findings"), all 229 with PDFs. **Parse: all 229 done
(2026-12-19)**, 0 failed; citation index rebuilt. Next: the chronological ingest sweep, applying the per-paper venue
findings. Merge `work/ingest` to main at each session wrap-up.

**2026-12-17: EMNLP 2026 and IJCNLP-AACL 2026 fetched** (fetch window locked to 2026-12-15). Next:
filter the 63 pending ACL Anthology records (filter agent; borderline ones to the review queue), then the
arXiv top-up 2026-10-01 to 2026-12-15 with dedup against the whole corpus (including the new ACL
records), filter, review, downloads and parse (with the DuraS2ST re-parse). `2608.09930` is switched to
its ACL version (`2026.emnlp-main.1857`) with `use_peer_reviewed.py` at its pre-flight.

**2026-12-16: Q4 record bootstrapped** at the Q3 quarter close. Q4 2026: 24 accepted (23 parsed), 14
ingested, 1 rejected. Next: check limits, ask which stream. For Q4 ingest, either pre-flight and ingest
the 24 accepted records, or first close the fetch gaps above (arXiv October onward, EMNLP and AACL 2026)
so batches run chronologically over a fuller quarter. Re-parse DuraS2ST `2609.33742` before its batch.

---

## Success Criteria

- All accepted Q4 2026 papers have `status: ingested` in `raw/metadata/`
- Health check passes corpus-wide with zero errors:
  ```bash
  .venv/bin/python scripts/health_check.py --module ingest --wiki-dir /Users/sribeiro/Documents/Coding/speech-generation-wiki/speech-generation-wiki-content-ingest
  ```
- Quarter close (protocol section 10) done, including archiving this record and bootstrapping Q1 2027's.

---

## Methodology

The procedure (cadence, per-paper cleanup and QC, tagging rules, claims format, interruption
recovery, commit workflow) is canonical in `docs/ingest-protocol.md` and the ingest `SKILL.md`.
This section keeps the scope precedents and gaps carried forward from the Q2 and Q3 2026 sweeps,
plus anything specific to Q4 2026.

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
- **Lip- and video-to-speech (standing rule, user 2026-12-17):** accept when the paper proposes a
  new speech-synthesis model from lips or video (text conditioning allowed) and evaluates the
  synthesized speech on quality or intelligibility; tag `TTS`. This settles the split precedent
  (SLD-L2S and LightL2S ingested, LTA-L2S and LipSody rejected after review); accepted under it:
  FlexLTS `2026.emnlp-main.737`, `2610.01012`. Other non-text inputs (MRI, EMG, brain signals) stay
  case by case; MRI-to-speech evaluation `2611.33786` rejected.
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
Q4 2026, tag `TTS` as the same fallback and flag it in the Manual Verification Queue rather than
inventing a new term unilaterally.

---

## Pre-flight venue findings (2026-12-18)

Acceptance comments on the 2026-12-17 fetch, checked against Crossref (title plus authors). Apply each at
the paper's own pre-flight (`use_peer_reviewed.py` where the PDF is free; otherwise preprint plus
`url_peer_reviewed` and the italic note, StellarTTS precedent). "Submitted to" comments are ignored.

**Verified, stays in Q4 (venue and date set at ingest):**

| ID | Venue | Crossref | Date to use | Source PDF |
|----|-------|----------|-------------|------------|
| `2610.20181` | IEEE TASLP | `10.1109/taslpro.2026.3739170` | deposit 2026-10-01 (check the IEEE early-access date) | preprint (IEEE) |
| `2611.22593` | IEEE TASLP (2027 issue) | `10.1109/taslpro.2026.3751937` | deposit 2026-11-10 (check early access) | preprint (IEEE) |
| `2610.39885` | IEEE SPL | `10.1109/lsp.2026.3744302` | deposit 2026-10-16 (check early access) | preprint (IEEE) |
| `2611.25569` | IEEE SPL | `10.1109/lsp.2026.3754950` | deposit 2026-11-17 (check early access) | preprint (IEEE) |
| `2610.36911` | IberSPEECH 2026 | `10.21437/iberspeech.2026-55` | 2026-11-18 | ISCA archive PDF (free) |
| `2610.01012` | BMVC 2026 | `10.5244/c.40.65` | conference start date (verify; Crossref has year only, deposit 2026-11-25) | BMVA PDF (free) |

**Re-dated out of Q4 (user decision 2026-12-18):** `2610.06057` SPECOM 2026 -> Q3 2026 (2026-09-19);
`2611.32795` Speech Prosody 2026 -> Q2 2026 (2026-05-26); `2507.02115` SSW 13 -> Q3 2025 (2025-08-24);
and `2610.00063` -> Q3 2026 by its corrected arXiv date (2026-09-04). Record:
`docs/records/2026-12-18-q4-preflight-redating.yaml`. **Ingest them in this sweep as usual** (each page
carries its real date; select them explicitly, since date-window queries for Q4 no longer find them);
integration goes through the historical corrective queue (BACKLOG "Late additions to closed quarters").
Speech Prosody and SSW have free ISCA PDFs: switch with `use_peer_reviewed.py` at their pre-flight;
SPECOM (Springer) keeps the preprint with the link and note.

**Pending acceptances (keep the arXiv date and the "authors state that the paper is accepted to X"
sentence):** SLT 2026 `2610.14479`, `2610.17716`, `2610.29150`, `2611.29557`, `2611.36921`,
`2612.05671` (not on Crossref yet); SOICT 2026 `2610.25394`; WIFS 2026 `2611.04511`; AAAI 2027
`2612.06192`, `2612.10275`, `2612.20609`, `2612.21367`; Findings of EACL 2027 `2611.30927`.
NeurIPS 2026 `2610.04651`, `2611.05638`, `2611.12527`, `2611.18898` and the RTCA workshop paper
`2610.08887` are behind the OpenReview gate (browser check by the user if wanted; the conference
falls in Q4, so the quarter does not change). `2611.36104` says "Accepted version (post-print),
(c) 2026 IEEE" with no venue: check page 1 at ingest.

## Pre-flighted queue: batches 1-5 (2026-12-19)

Order from `scripts/ingest/ingest_queue.py --from 2026-10-01 --to 2026-12-31 --extra 2610.00063
2610.06057 2611.32795 2507.02115`. Pre-flight done for all 25: dedup (2026-12-17 screen), venue check,
proceedings switches and re-parse, page-1 scan, citing-page grep (no existing page cites any of them).
Each prompt is `Ingest paper {id}` + the verbatim block in `docs/ingest-standing-block.md` + the note
below ("none" = no paper-specific note).

| Batch | # | ID | Paper | Paper-specific note |
|---|---|---|---|---|
| 1 | 1 | `2507.02115` | Pronunciation editing for Finnish (SSW 13) | Switched to the ISCA version: primary `paper.md`, `preprint/` context only; verify numbers against `raw/papers/2507.02115.peer-reviewed.pdf`; card `SSW 2025 · 2025 · Workshop` with `[→ Paper]` (ISCA) and `[→ Preprint]` (arXiv); no italic note. Late addition dated 2025-08-24 (Q3 2025). |
| 1 | 2 | `2611.32795` | Is prosody encoded in Mimi? (Speech Prosody 2026) | Switched to the ISCA version, as above (`.peer-reviewed.pdf`); card `Speech Prosody · 2026 · Conference`. Late addition dated 2026-05-26 (Q2 2026). Analysis paper accepted on `codec` (Mimi probing). |
| 1 | 3 | `2610.00063` | Pushing CPU speech synthesis to the wall | Technical report: card `arXiv · 2026 · Preprint`. Late addition dated 2026-09-04 (Q3 2026). |
| 1 | 4 | `2610.06057` | Objective evaluation of modern TTS for Turkish (SPECOM 2026) | Preprint source (Springer PDF not retrievable): card `arXiv · 2026 · Preprint`, `url_peer_reviewed` set; one italic note after the abstract: "A [peer-reviewed version](https://doi.org/10.1007/978-3-032-37867-5_31) appeared at SPECOM 2026. This page, including its metrics and claims, summarizes the arXiv preprint." Late addition dated 2026-09-19 (Q3 2026). |
| 1 | 5 | `2610.01952` | Shared-state local translations for training-free VC | none |
| 2 | 6 | `2610.01961` | Multi-sample synthetic supervision for accent conversion | none |
| 2 | 7 | `2610.03058` | Unsupervised phase and frequency tracking by inverse vocoding | none (accepted at 0.72: vocoder framed partly as F0 tracking; check the TTS relevance holds in the paper) |
| 2 | 8 | `2610.03390` | DriftTTS (few-step TTS without distillation) | Same-name system: `2610.22960` is a different DriftTTS (different authors and method); say so and never link one for the other. |
| 2 | 9 | `2610.04235` | Learning to watermark speech synthesis | none |
| 2 | 10 | `2610.04488` | Can LLM agents automate RL for TTS? | none |
| 3 | 11 | `2610.04757` | Prompt-consistency inference for zero-shot flow-matching TTS | none |
| 3 | 12 | `2610.05215` | NeuMark-Native watermarking | none |
| 3 | 13 | `2610.05575` | Can prosodic style be inferred from text alone? | Accepted by the user under the design-input precedent (analysis framed as testing an expressive-TTS assumption, no system built); describe it as analysis, no architecture tags. |
| 3 | 14 | `2607.03666` | TRACE-EVC (text-guided emotional VC) | none |
| 3 | 15 | `2610.06817` | Paradee (Kokoro-82M distilled to 8M) | none |
| 4 | 16 | `2610.07524` | Region-aware masking for cross-lingual TTS | none |
| 4 | 17 | `2607.10162` | Hearing like humans? Sound symbolism in TTS | none ("Submitted to SLT 2026" is not an acceptance) |
| 4 | 18 | `2609.18677` | Voice of Reason (spoken math RL, COLM 2026) | Switched to the COLM 2026 proceedings version (PDF found by the user, 2026-12-19): primary `paper.md`, `preprint/` context only; verify numbers against `raw/papers/2609.18677.peer-reviewed.pdf`; card `COLM · 2026 · Conference` with `[→ Paper]` (COLM proceedings) and `[→ Preprint]` (arXiv); no italic note. |
| 4 | 19 | `2609.27599` | EmphTTS | none ("Submitted to ICASSP 2027") |
| 4 | 20 | `2610.07647` | Loud and Clear (activation steering for intelligibility) | none |
| 5 | 21 | `2610.07727` | HiPLEX (full-duplex RL) | none |
| 5 | 22 | `2610.08276` | Training-free voice anonymization | none |
| 5 | 23 | `2610.08887` | Emotion directions in Moshi | Pending acceptance: end Field Significance with "The authors state that the paper is accepted to the NeurIPS 2026 Workshop on Real-Time Conversational Agents (RTCA); this page summarizes the arXiv preprint." |
| 5 | 24 | `2610.09211` | BanglaBox | none |
| 5 | 25 | `2610.14056` | Hearing's blind spots (perceptual compute allocation) | none (accepted at 0.72: TTS compute study without demonstrated savings; check the claims stay within what is measured) |

NeurIPS 2026 papers later in the queue (all dated 2026-12-07, verified by the user 2026-12-19):
VIPBench `2611.05638` and WaveGen `2611.12527` are camera-readies presented as NeurIPS (card `NeurIPS ·
2026 · Conference`, `[→ Paper]` forum, `[→ Preprint]` arXiv); `2611.18898` is the pre-acceptance arXiv
version: card `arXiv · 2026 · Preprint` plus the italic note "A [peer-reviewed version](https://openreview.net/forum?id=n0PEFDbLxC)
appeared at NeurIPS 2026. This page, including its metrics and claims, summarizes the arXiv preprint."

Moved out of the first 25 by the pre-flight: `2610.01012` (BMVC 2026, now 2026-11-23), GS-Codec
`2610.04651` and EchoChat `2610.04826` (NeurIPS 2026, now 2026-12-07, user-verified forum links), and
the four EMNLP/IJCNLP-AACL workshop papers (now dated 2026-10-28/29 from their page-1 notices).

## Pre-flighted queue: batches 6-11 (2026-12-20)

Order from `scripts/ingest/ingest_queue.py --from 2026-10-01 --to 2026-12-31` after the venue pass.
Pre-flight done for all 30 plus two reserves: dedup against the whole corpus (title, abstract word
overlap, full-name author overlap; no duplicate, the highest abstract similarity 0.19, author overlaps are
same-group papers on other systems), page-1 scan, Crossref recheck of the SLT acceptances (still
absent), citing-page grep (no existing page cites any of them). None passed through the review queue.
Prompts as before: `Ingest paper {id}` + `docs/ingest-standing-block.md` + the note below.

Venue pass: `2610.20181` IEEE TASLP verified (Crossref), Early Access 2026-10-01 read by the user on
IEEE Xplore: `journal_date` set, re-dated 2026-10-14 -> 2026-10-01 (stays Q4, moves to the front).
DELTA-TTS `2607.04140`: the user found the ICML 2026 SPIGM workshop paper (OpenReview
`v2DbAIl7sf`); ICML workshops are non-archival (`2607.00946` precedent), so the arXiv date and preprint
card stay. Its v3 page 1 carries a NeurIPS 2026 camera-ready footer that nothing else supports: the
page does not mention NeurIPS.

| Batch | # | ID | Paper | Paper-specific note |
|---|---|---|---|---|
| 6 | 1 | `2610.20181` | Noise-aware Lombard TTS via Flow-GRPO (IEEE TASLP) | Preprint source (IEEE PDF not retrievable): card `arXiv · 2026 · Preprint`, `url_peer_reviewed` set; one italic note after the abstract: "A [peer-reviewed version](https://doi.org/10.1109/TASLPRO.2026.3739170) appeared in IEEE Transactions on Audio, Speech and Language Processing. This page, including its metrics and claims, summarizes the arXiv preprint." `published_date` 2026-10-01 is the journal Early Access date; copy the date fields from metadata. |
| 6 | 2 | `2610.09448` | Mask-and-replace diffusion for zero-shot TTS | none |
| 6 | 3 | `2610.09831` | Gender-bias calibration in instruction TTS | Same four authors as the Binding Effect paper `2603.20743` (has a page); link it only if this paper cites it. |
| 6 | 4 | `2610.10415` | SteerSpeech | none |
| 6 | 5 | `2608.16235` | Speaker-normalized semantic tokens (NormToken) | The v2 PDF is retitled "NormToken: Speaker- and Duration-Normalized Semantic Speech Tokens via Iterative S2U-T2U Refinement": keep the metadata title in the frontmatter, call the system NormToken (Joycent precedent). |
| 7 | 6 | `2610.11437` | EDICT (global timbre editing, local instruction control) | none |
| 7 | 7 | `2610.11461` | Speech-rewarded style planning for conversational TTS | none |
| 7 | 8 | `2607.29125` | M3-DuplexBench | Page 1 is an unfilled IEEE-journal template and the comment says "Submitted to SLT 2026": a submission, preprint card, no acceptance sentence. |
| 7 | 9 | `2609.29217` | AdaptDuplex | none |
| 7 | 10 | `2610.12993` | E3-System | none |
| 8 | 11 | `2609.11523` | Post-training zero-shot TTS for emotion and duration control | none |
| 8 | 12 | `2610.14479` | AphaVoice | Pending acceptance: end Field Significance with "The authors state that the paper is accepted to IEEE SLT 2026; this page summarizes the arXiv preprint." |
| 8 | 13 | `2610.14694` | VoTSpeech | none |
| 8 | 14 | `2610.14776` | Audio8-TTS (compact 0.6B TTS) | none |
| 8 | 15 | `2610.15082` | GAMW (mel-domain watermarking inside TTS generation) | none (watermarking built into TTS generation is in scope) |
| 9 | 16 | `2610.15353` | KOMOS (Korean MOS predictor) | none |
| 9 | 17 | `2607.23027` | Singlish zero-shot TTS fine-tuning | Singlish is a variety of English: no `multilingual-tts` (single-language adaptation). |
| 9 | 18 | `2608.07462` | SemBridge | SemaVoice `2605.16964` is a different system; never link one for the other. |
| 9 | 19 | `2609.29889` | EditVoice | none |
| 9 | 20 | `2610.16036` | Prime-EVC | none |
| 10 | 21 | `2610.16276` | Preference post-training of continuous AR speech LMs | none |
| 10 | 22 | `2610.17461` | Distilling text LMs into speech-to-speech LMs | none |
| 10 | 23 | `2607.04140` | DELTA-TTS | Non-archival workshop: preprint card; end Field Significance with "The paper was presented at the non-archival ICML 2026 Workshop on Structured Probabilistic Inference & Generative Modeling; this page summarizes the arXiv preprint." Do not mention NeurIPS (the v3 page-1 footer is unverified). |
| 10 | 24 | `2609.08703` | TontaubeV1 | none |
| 10 | 25 | `2610.17716` | Contrastive VC for electrolaryngeal speech | Pending acceptance: "The authors state that the paper is accepted to IEEE SLT 2026; this page summarizes the arXiv preprint." Same group as `2606.01905` (has a page); link it only if cited. |
| 11 | 26 | `2610.17838` | On-policy one-shot speaker personalization | none |
| 11 | 27 | `2610.18247` | PACT (expressive voice-preserving S2ST) | Same authors as StressTransfer `2510.13194` and `2606.15266` (both have pages); link them only if cited. |
| 11 | 28 | `2610.19499` | Revise-TTS | none |
| 11 | 29 | `2610.19553` | Training-free long-form full-stream TTS | Analyzes VoXtream2 (`2603.13518`, has a page). |
| 11 | 30 | `2610.19774` | Long-prompt zero-shot TTS benchmark (LP-TTS-Bench) | none |

Reserves, pre-flighted: `2610.20172` MultiPartyTurnBench (TurnBench precedent; note none) and
`2610.20955` codec probing for speaker traits (in scope on `codec`, as the Mimi probing paper; note none).

**Next batch, pre-flighted 2026-12-21** (queue order after the two reserves; same checks: whole-corpus dedup
by title, abstract and full-name authors, page-1 scan, citing-page grep, review queue; no duplicates, no
citing pages, none from the review queue):

| # | ID | Paper | Paper-specific note |
|---|---|---|---|
| R1 | `2610.20172` | MultiPartyTurnBench | none (TurnBench precedent) |
| R2 | `2610.20955` | Codec probing for speaker traits | none (in scope on `codec`) |
| 31 | `2610.21143` | CoSTA (compressed speech tokens for spoken dialogue models) | none (code released, per the arXiv comment) |
| 32 | `2610.21452` | ELLSA 2 (full-duplex speech with expressions and gestures) | Same group as SALMONN-omni (`neurips-2025-AsRB5nmlOD`, 7 of 8 authors); link it only if cited. The first ELLSA has no corpus page. Gesture and expression generation is in scope as part of a full-duplex speech dialogue model; tag only the speech side. |
| 33 | `2607.18317` | TTSYoruba (rule-based concatenative diphone TTS) | "Currently under review at Speech Communication" is a submission: preprint card, no acceptance sentence. Single language: no `multilingual-tts`, and no `multilingual` in `task` (the filter added it). Concatenative diphone synthesis has no architecture term: `architecture: []`. Its MOS study has 50 listeners. Published date 2026-10-16 is the v5 version date. |

## Pre-flighted queue: batches 12-17 (2026-12-23)

Queue order from `scripts/ingest/ingest_queue.py --from 2026-10-01 --to 2026-12-31`, #34-#63 (after the
switch below `2608.09930` sorts after `2610.32214`). Same checks as batches 6-11, all 30 clean: whole-corpus
dedup (title, abstract, full-name authors; no duplicates, overlaps are same-group papers on other systems),
page-1 scan of every PDF (no prior-publication notices; ACL records carry the EMNLP 2026 notice), Crossref
recheck of the pending acceptances (SOICT `2610.25394`, SLT `2610.29150`: still absent), citing-page grep
(only NSV-Shift `2609.33899` lists `2608.19515` in `related_papers`), review queue (`2607.08409` and
`2026.emnlp-industry.77` accepted there by the user: tell the agent not to stop on scope).

Venue pass: `2608.09930` switched to its EMNLP 2026 version (`use_peer_reviewed.py --from-duplicate`,
`2026.emnlp-main.1857`; re-dated 2026-10-22 -> 2026-10-24) and re-parsed from the Anthology PDF (preprint parse
in `preprint/`). arXiv twins found for four ACL-canonical records (title words plus first-author surname,
author lists identical) and set as `url_preprint`: `2026.emnlp-industry.77` -> 2609.00441,
`2026.emnlp-main.1151` -> 2606.01804, `2026.emnlp-main.1277` -> 2610.12248, `2026.emnlp-main.2331` ->
2606.11167; none for `2026.emnlp-industry.226`, `2026.emnlp-main.202`, `.2349`, `.2541`.

Scope matches (surfaced, not re-decided): Hear2Act `2608.19515` is a spoken-assistant behaviour benchmark
with instruction-TTS-rendered user audio (AURA / VoiceAgentBench and NSV-Shift precedents); EgoVoice
`2026.emnlp-main.1277` fine-tunes an omni model with speech output on IndexTTS2-resynthesized data (when to
speak: turn-taking precedent); Audio Front-End Decoupling `2026.emnlp-industry.226` measures commercial TTS
as a stand-in for real callers on VAD and turn detection (`2506.04077` shape); Where Does Timbre Hide
`2610.29150` is a speaker-information probing study framed for generation with a 45-listener test (codec
probing `2610.20955` precedent).

| Batch | # | ID | Paper | Paper-specific note |
|---|---|---|---|---|
| 12 | 34 | `2610.22960` | DriftTTS (one-stage, single-step) | A different system from the DriftTTS page `2610.03390`; never link one for the other. |
| 12 | 35 | `2610.23678` | Qwen3-TTS conditioning, domains and failure modes | Analysis of Qwen3-TTS (`2601.15621`, has a page); link baselines with pages. |
| 12 | 36 | `2608.19515` | Hear2Act | NSV-Shift `2609.33899` (has a page) lists this paper; link it only if this paper cites it. In scope as a spoken-assistant benchmark (VoiceAgentBench precedent): do not stop on scope. |
| 12 | 37 | `2610.25259` | VoxDub (bilingual lip-synced dubbing dataset) | none |
| 12 | 38 | `2610.25394` | MixiSpeech (one-step Vietnamese TTS) | Pending acceptance: end Field Significance with "The authors state that the paper is accepted to SOICT 2026; this page summarizes the arXiv preprint." |
| 13 | 39 | `2610.25942` | Speech LLMs that breathe (non-verbal vocalizations) | Same group as VocalNet `2025.emnlp-main.989` and VocalBench `2505.15727` (both have pages); link them only if cited. |
| 13 | 40 | `2610.26168` | VISAGENT | none |
| 13 | 41 | `2610.27403` | Steering intonational tunes in TTS | Same two authors as `2603.14035` (has a page); link it only if cited. |
| 13 | 42 | `2607.08409` | Better Call GRPO (synthetic-speech-only training) | Accepted by the user in the review queue: do not stop on scope. "Submitted to SLT 2026" is a submission: preprint card, no acceptance sentence. |
| 13 | 43 | `2610.28035` | LoCA | none |
| 14 | 44 | `2609.29768` | Looped transformers for flow-matching TTS | none |
| 14 | 45 | `2610.29150` | Where Does Timbre Hide? | Pending acceptance: "The authors state that the paper is accepted to IEEE SLT 2026; this page summarizes the arXiv preprint." Probing study, no dedicated VC system: no `VC` task tag (the filter added it). |
| 14 | 46 | `2610.29345` | Decodability Is Not Controllability | Same five authors as `2610.29351` (#53, no page yet): do not link it. |
| 14 | 47 | `2610.29434` | RubatoCodec | none |
| 14 | 48 | `2610.30470` | HeyGen Voice (technical report) | Technical report: preprint card. |
| 15 | 49 | `2610.30477` | EmoFI-TTS | none |
| 15 | 50 | `2610.26929` | ShlokaDhara (Sanskrit recitation corpus) | Single language: no `multilingual-tts`. |
| 15 | 51 | `2610.29351` | Dual-reference guidance for accent control | Same authors as `2610.29345` (#46, ingested by then); link it only if cited. |
| 15 | 52 | `2610.31796` | DRAMA-Eval | Same group as VoiceSculptor `2601.10629` and `2609.14740` (have pages); link them only if cited. |
| 15 | 53 | `2610.32042` | X-Dubbing | Same group as Dub-S2ST `2025.findings-emnlp.524` (has a page) and DIAL-S2ST (#54); link Dub-S2ST only if cited. |
| 16 | 54 | `2610.32214` | DIAL-S2ST | Same group as X-Dubbing (#53, ingested by then) and Dub-S2ST; link them only if cited. |
| 16 | 55 | `2608.09930` | Beyond Naturalness (probing automated TTS evaluators) | EMNLP 2026 version: card `EMNLP · 2026 · Conference`, `[→ Paper]` ACL Anthology plus `[→ Preprint]` arXiv; the parse is the Anthology PDF; copy the date fields from metadata. Same group as EVA-Bench `2026.findings-emnlp.2182` (no page yet): do not link it. |
| 16 | 56 | `2026.emnlp-industry.226` | Audio Front-End Decoupling | Industry track: card `EMNLP 2026 (Industry) · 2026 · Conference`; no arXiv twin. In scope (synthetic-voice evaluation for voice agents): do not stop on scope. |
| 16 | 57 | `2026.emnlp-industry.77` | Conversation Coach | Accepted by the user in the review queue: do not stop on scope. Card `EMNLP 2026 (Industry) · 2026 · Conference`, `[→ Preprint]` 2609.00441. |
| 16 | 58 | `2026.emnlp-main.1151` | SpeechEditBench | Card `EMNLP · 2026 · Conference`, `[→ Preprint]` 2606.01804. Same group as NormToken `2608.16235` and DSA-Tokenizer `2601.09239`; link them only if cited. |
| 17 | 59 | `2026.emnlp-main.1277` | EgoVoice | Card `EMNLP · 2026 · Conference`, `[→ Preprint]` 2610.12248. |
| 17 | 60 | `2026.emnlp-main.202` | TTS-Hub (modular LoRAs) | Card `EMNLP · 2026 · Conference`; no arXiv twin. |
| 17 | 61 | `2026.emnlp-main.2331` | Multi-faceted interactivity alignment (full-duplex) | Card `EMNLP · 2026 · Conference`, `[→ Preprint]` 2606.11167. Same group as MoshiRAG `2604.12928` and Moshi `2410.00037` (have pages); link them only if cited. |
| 17 | 62 | `2026.emnlp-main.2349` | Model Interruption Bench | Card `EMNLP · 2026 · Conference`; no arXiv twin. Same group as the Full-Duplex-Bench pages (`2503.04721`, `2507.23159`, `2510.07838`); link them only if cited. |
| 17 | 63 | `2026.emnlp-main.2541` | TTS^2 (test-time scaling for flow TTS) | Card `EMNLP · 2026 · Conference`; no arXiv twin. |

## Pre-flighted queue: batches 18-19 (2026-12-23)

Queue order from `scripts/ingest/ingest_queue.py --from 2026-10-01 --to 2026-12-31`, #64-#73, all EMNLP 2026
Anthology records (canonical, dated 2026-10-24). Same checks as batches 12-17, all 10 clean: whole-corpus dedup
(no duplicates; `2026.emnlp-main.378`'s arXiv version `2610.05080` is already a rejected duplicate), page 1 carries
the EMNLP 2026 proceedings or Findings notice on every PDF, no corpus page cites any of the ten or their arXiv
twins, all parsed. Review queue: `2026.emnlp-main.2700`, `.381` and `.737` were accepted there by the user on
2026-12-17 (tell the agent not to stop on scope).

Venue pass: arXiv twins set as `url_preprint` for six records (author lists identical; DuplexGen's Anthology
"Tony Woo" is arXiv "Sang Hoon Woo"): `.2618` -> 2607.26178, `.2700` -> 2602.07036, `.378` -> 2610.05080,
`.406` -> 2609.00562, `.995` -> 2609.03321, `2026.findings-emnlp.1201` -> 2603.23346; none for `.267`, `.381`,
`.737`, `2026.findings-emnlp.1120`.

Scope matches (surfaced, not re-decided): MENASpeechBank `.2700` evaluates its speaker-conditioned synthetic
user speech against human speech (`2506.04077` shape); Unlocking the Spoken Style `.381` is a narrow accept as
a text front-end for TTS (written-to-spoken rewriting; no speech may be synthesized; not a precedent for general
LLM output-style papers); FlexLTS `.737` is lip-to-speech synthesis (SLD-L2S `2602.11477` and LightL2S
`interspeech-2025-1478` precedent, standing rule 2026-12-17); EmbodiChat `.267` drives talking faces from TTS
acoustic representations in a real-time dialogue system (speech-side tags only).

| Batch | # | ID | Paper | Paper-specific note |
|---|---|---|---|---|
| 18 | 64 | `2026.emnlp-main.2618` | DuplexGen (turn-taking dialogue synthesis) | Card `EMNLP · 2026 · Conference`, `[→ Preprint]` 2607.26178. Same group as Behavior-SD `2025.naacl-long.484` (has a page); link it only if cited. StreamAlign `2026.findings-emnlp.2270` (same authors, no page yet): do not link. |
| 18 | 65 | `2026.emnlp-main.267` | EmbodiChat | Card `EMNLP · 2026 · Conference`; no arXiv twin. Speech-side tags only (talking-face generation has no concept). |
| 18 | 66 | `2026.emnlp-main.2700` | MENASpeechBank | Card `EMNLP · 2026 · Conference`, `[→ Preprint]` 2602.07036. Accepted by the user in the review queue: do not stop on scope. Same group as BnTTS `2025.findings-naacl.279` (has a page); link it only if cited. |
| 18 | 67 | `2026.emnlp-main.378` | Sparse emotion-control circuit in LLM-based TTS | Card `EMNLP · 2026 · Conference`, `[→ Preprint]` 2610.05080. Same group as the SAE emotion-control page `2606.01479`, Emo-BPO `interspeech-2026-1613` and AffectCodec `2605.11098` (have pages); link them only if cited. |
| 18 | 68 | `2026.emnlp-main.381` | Unlocking the Spoken Style (orality control) | Card `EMNLP · 2026 · Conference`; no arXiv twin. Accepted by the user in the review queue as a text front-end for TTS: do not stop on scope. If no speech is synthesized, say so plainly and use no speech-output tags. |
| 18 | 69 | `2026.emnlp-main.406` | BiMTokenizer | Card `EMNLP · 2026 · Conference`, `[→ Preprint]` 2609.00562. |
| 19 | 70 | `2026.emnlp-main.737` | FlexLTS (lip-to-speech) | Card `EMNLP · 2026 · Conference`; no arXiv twin. Accepted by the user in the review queue: do not stop on scope. |
| 19 | 71 | `2026.emnlp-main.995` | Decoupled data for FSM-based full-duplex dialogue | Card `EMNLP · 2026 · Conference`, `[→ Preprint]` 2609.03321. |
| 19 | 72 | `2026.findings-emnlp.1120` | Multi-neighbor token prediction for codec LMs | Card `EMNLP 2026 (Findings) · 2026 · Conference`; no arXiv twin. Same group as EmoVoice `2504.12867`, VARSTok `2509.04685` and UniCodec `2025.acl-long.937` (have pages); link them only if cited. |
| 19 | 73 | `2026.findings-emnlp.1201` | RelayS2S | Card `EMNLP 2026 (Findings) · 2026 · Conference`, `[→ Preprint]` 2603.23346. |

## Pre-flighted queue: batches 38-49 (2026-12-26)

Queue order from `scripts/ingest/ingest_queue.py --from 2026-10-01 --to 2026-12-31`, #166-#225 (queue positions 1-60;
the whole remaining Q4 queue). Same checks as batches 32-37:
- whole-corpus title dedup (only generic "Technical Report" matches and LRAC 2025 baselines `2510.00264`, all distinct papers);
- an author screen against ingested records (all overlaps are distinct papers);
- page 1 of every PDF read with `pypdfium2`;
- a citing-page grep under each ID (no page cites any of the sixty);
- an arXiv twin search (no twins);
- all sixty are parsed;
- review-queue decisions checked (`2610.04826`, `2612.41148`, `2612.21664`, `2612.28729` accepted in triage).

Venue pass (Crossref title search: none of the acceptance claims below has a record yet):
- **NeurIPS 2026 (dated 2026-12-07, forum links user-verified 2026-12-19):** GS-Codec `2610.04651`, EchoChat `2610.04826`,
  VIPBench `2611.05638` and WaveGen `2611.12527` carry the NeurIPS camera-ready footer on page 1: NeurIPS card, no italic
  note. `2611.18898` is the pre-acceptance arXiv version: preprint card plus the italic note.
- **Pending acceptances (arXiv date plus "The authors state that the paper is accepted to X; this page summarizes the arXiv
  preprint."):** IEEE SLT 2026 `2612.05671`, `2612.29967`; AAAI 2027 `2612.06192`, `2612.10275`, `2612.20609`, `2612.21367`,
  `2612.33294`, `2612.37696`; ICLR 2027 `2612.30247`, `2612.36528`, `2612.38256` (page-1 headers; OpenReview is gated, so
  unverifiable).
- **Not acceptances (preprints, no sentence):** "Submitted to" OJSP (`2612.00824`) and ICASSP 2027 (`2610.34653`); "Under
  review" (`2612.23558`); "Work in progress" (`2612.05670`); IEEE-member template only (`2611.25503`).
- **Version date:** `2611.25503` is ingested from v2 (2026-12-16).
- **Scope (the three open checks):** `2612.38256` Agreeing on Allocation is in scope: it changes the reconstruction and is
  evaluated on speech (PESQ, a listening study), unlike rejected `2610.20471`. `2612.39974` SpeechReader is in scope: its
  decoder synthesizes speech, and editing and voice cloning are evaluated. `2612.25816` SOFT replies in text only
  (Limitations: "both replying in text"; raters listen to the user's clip). Precedent is split between same-group
  ParaBridge `2606.10581` (text replies, ingested) and EMODE `2610.06956` (rejected). **User 2026-12-27: accept, as for
  ParaBridge; the page must state that the model replies in text and no speech is generated or evaluated.**
- **Scope notes:** RoCS-Turn `2612.10891` generates no speech (turn-taking predictor, Phoenix-VAD precedent) and
  Duplex-Qwen3-4B `2612.28729` must state that no speech is generated or evaluated.

Author-overlap notes name papers with a page that share several authors. They are not affiliation claims, so verify against
the PDF, and link them only if the paper cites them.

| Batch | # | ID | Paper | Paper-specific note |
|---|---|---|---|---|
| 38 | 166 | `2610.36777` | S3-S2ST (semantically supervised streaming S2ST) | `task: [SCA]`; `speech-to-speech` (S2S translation). Same group as X-Translator `2607.17544` (5 of 10) and #200 `2612.14337`; link if cited. |
| 38 | 167 | `2612.00824` | UTMOST (multi-task emotional-TTS quality predictor) | Submitted to OJSP (preprint). `task: [TTS, evaluation]`. `evaluation-metrics` precedent (validated against human ratings). Same group as `2610.09448` (5 of 8). |
| 38 | 168 | `2612.01343` | BA (Egyptian Arabic voice cloning; metrics pick the wrong model) | Single author (Queen's University). Metric-selection finding: `evaluation-metrics` precedent; `subjective-evaluation` only with real listeners. |
| 38 | 169 | `2612.01849` | Dr.EMO (de-biased reward optimization for emotional TTS) | Same group as `2603.16483` (7 of 10), StyleBench `2603.07599`, SageLM `2508.20916`. |
| 38 | 170 | `2612.05282` | Reveal time distribution distillation (masked diffusion TTS) | Masked diffusion: `architecture: [diffusion]` (MaskGCT precedent). Same group as #185 `2612.12071`. |
| 39 | 171 | `2612.05410` | Caesura (conversational speech pretraining for TTS) | Single author (Manifestro). Caesura 0.6B; companion of #224 Caesura 1.3 `2612.38790`. |
| 39 | 172 | `2612.05670` | Heard but Not Spoken (paralinguistic bottleneck in SLMs) | "Work in progress" (preprint). Generates spoken responses (text and speech tokens). Overlap MP-Bench `2026.findings-emnlp.1437`. |
| 39 | 173 | `2612.05671` | EmoPilot (label-free emotion cue prediction) | SLT 2026 pending sentence (IEEE copyright line on page 1; not on Crossref). |
| 39 | 174 | `2612.06192` | Mask-driven multi-token prediction for speech LLMs | AAAI 2027 pending sentence. `task: [SCA, TTS]`. Overlap UNISON `2605.31530`, SemaVoice `2605.16964`. |
| 39 | 175 | `2612.07608` | Uzbek TTS data requirements (F5-TTS vs VITS) | Same two authors as #213 `2612.34401`. F5-TTS is `2025.acl-long.313`. |
| 40 | 176 | `2612.07804` | VoXtream3 (streaming multilingual TTS) | Technical report (preprint card). KTH; same three authors as VoXtream `2509.15969` and VoXtream2 `2603.13518`. Apply the `multilingual-tts` rule. |
| 40 | 177 | `2612.08475` | Spero-1 (open-weight English TTS) | Technical report. Same four authors as Antalia-2 Mini `2611.13811`; organization from page 1. |
| 40 | 178 | `2612.11830` | SkyAudio-V1 (full-scene audio understanding, generation, editing) | Skywork AI. Unified speech, music and sound model: tag the speech side only. Apply the `multilingual-tts` rule. |
| 40 | 179 | `2610.04651` | GS-Codec (Gaussian-splatting codec bottleneck) | NeurIPS camera-ready (page-1 footer): card `NeurIPS · 2026 · Conference`, `[→ Paper]` forum (`url_peer_reviewed`), `[→ Preprint]` arXiv; no italic note. `task: [codec]`. |
| 40 | 180 | `2610.04826` | EchoChat (empathetic spoken dialogue reasoning) | NeurIPS camera-ready (page-1 footer): card `NeurIPS · 2026 · Conference`, `[→ Paper]` forum (`url_peer_reviewed`), `[→ Preprint]` arXiv; no italic note. Accepted in triage (spoken responses generated and rated): do not stop on scope. |
| 41 | 181 | `2611.05638` | VIPBench (voice identity perception benchmark) | NeurIPS camera-ready (page-1 footer): card `NeurIPS · 2026 · Conference`, `[→ Paper]` forum (`url_peer_reviewed`), `[→ Preprint]` arXiv; no italic note. `subjective-evaluation` only if real listeners judge audio. |
| 41 | 182 | `2611.12527` | WaveGen (end-to-end waveform generation) | NeurIPS camera-ready (page-1 footer): card `NeurIPS · 2026 · Conference`, `[→ Paper]` forum (`url_peer_reviewed`), `[→ Preprint]` arXiv; no italic note. Same two authors as PeriodWave `iclr-2025-tQ1PmLfPBL` and others. |
| 41 | 183 | `2611.18898` | Factorized self-supervised speech tokenization | Pre-acceptance arXiv version: preprint card plus the italic note "A [peer-reviewed version](https://openreview.net/forum?id=n0PEFDbLxC) appeared at NeurIPS 2026. This page, including its metrics and claims, summarizes the arXiv preprint." (user-verified 2026-12-19). `task: [codec]`. Ubisoft La Forge; overlap kNN-VC `2305.18975`, LinearVC. |
| 41 | 184 | `2612.10275` | One Voice, Unlimited Singing (speech-based singing voice cloning) | AAAI 2027 pending sentence. `task: [singing]`. |
| 41 | 185 | `2612.12071` | Codec latents as flow-matching TTS targets | IIT Madras; same group as #170 `2612.05282`; overlap `2026.multilll-1.6`. |
| 42 | 186 | `2612.12745` | Continuous TTS interface for dysarthric speech reconstruction | `task: [VC]`; apply the VC rule. |
| 42 | 187 | `2612.13684` | AmphionLive (open full-duplex voice agent) | Technical report. Amphion; same group as `2611.06982` (7 of 10). |
| 42 | 188 | `2612.14317` | Easy to Reconstruct, Hard to Generate (target writability) | Analysis of generation targets. `task: [TTS, SCA]`; `evaluation-metrics` only under the precedent. |
| 42 | 189 | `2612.14602` | Content-stratified evaluation of adapted codec TTS (health communication) | `task: [TTS, evaluation]`. Apply the `multilingual-tts` rule. |
| 42 | 190 | `2610.34653` | Heard Enough to Act (early tool calling) | Submitted to ICASSP 2027 (preprint). Spoken agent: speech in, tool calls out; TTS only builds the corpus and earns no concepts. |
| 43 | 191 | `2612.16022` | LongCat-AudioDiT2 (unified post-training, AR and NAR diffusion TTS) | Meituan; same six authors as LongCat-AudioDiT `2603.29339`. Continuous-latent AR branch keeps `autoregressive-codec-tts` (DiTAR precedent). |
| 43 | 192 | `2612.41148` | I, ERICA (embodied real-time codec agents) | Accepted in triage (streaming TTS model is a substantive, evaluated contribution): do not stop on scope. Tag the speech side only. |
| 43 | 193 | `2610.25292` | Does expert supervision improve TTS? (preference optimization study) | NUS; same three authors as `2603.05373`. |
| 43 | 194 | `2612.18324` | WaveRL (RL for expressive speech distillation in LALMs) | Same group as WavAlign `2026.findings-acl.114` and VoxMind `2604.15710`. |
| 43 | 195 | `2612.10891` | RoCS-Turn (turn-taking prediction on real user conversations) | Turn-taking predictor; generates no speech (stated in the paper): page must say so. Phoenix-VAD `2509.20410` precedent. |
| 44 | 196 | `2612.20156` | Irodori-TTS v5 technical report | Technical report; independent researcher. |
| 44 | 197 | `2612.20173` | Orpheus-3B fine-tuned for Tajik | 4 pages; Saidzoda AI Lab. |
| 44 | 198 | `2612.20609` | LISTEN (listwise speech reward model) | AAAI 2027 pending sentence. `task: [TTS, evaluation]`. Overlap Tenlai-TTS 2.0 `2611.29226` (5 of 10). |
| 44 | 199 | `2612.20795` | Hojo-TTS-Light V2 technical report | Technical report (HojoAI). Overlap Revise-TTS `2610.19499`. |
| 44 | 200 | `2612.14337` | Cross-lingual voice-preservation evaluation in S2ST | `task: [SCA, evaluation]`. Same group as #166 S3-S2ST. |
| 45 | 201 | `2612.21367` | EchoSeal (generative speech watermarking) | AAAI 2027 pending sentence. Watermarking: `task: [TTS]` (GAMW `2610.15082` precedent). |
| 45 | 202 | `2612.21664` | Fish Audio Realtime1-Mini technical report | Accepted in triage (speech-in, text-out reasoning core of a full-duplex voice agent): do not stop on scope; the page states its own model outputs text. |
| 45 | 203 | `2612.21839` | AFTER (intrinsic alignment feedback for TTS) | SJTU X-LANCE; overlap dots.tts `2606.07080`, LSCodec. |
| 45 | 204 | `2612.21896` | BED (boundary and expansion driven acceleration) | Tsinghua; overlap `interspeech-2026-1069`, TC-DBI `interspeech-2026-1242`. |
| 45 | 205 | `2612.23558` | Bridge-Duplex (full-duplex S2S dialogue) | "Under review" (preprint). `speech-to-speech` (dialogue). |
| 46 | 206 | `2612.24460` | Small Enough for One Core (4.6M-parameter multilingual streaming TTS) | University of Belgrade. Apply the `multilingual-tts` rule. |
| 46 | 207 | `2611.25503` | Joint LM for in-the-wild speech-scene generation | v2 source (2026-12-16). IEEE-member template, no acceptance (preprint). SNU. |
| 46 | 208 | `2612.25816` | SOFT (test-time self-distillation for implicit response control) | Accepted by the user 2026-12-27 (ParaBridge `2606.10581` precedent): do not stop on scope. Replies are text only (Limitations: "both replying in text"; raters listen to the user clip); the page must say no speech is generated or evaluated. Same group as ParaBridge. |
| 46 | 209 | `2612.26159` | LIVoice-Simul technical report (simultaneous S2ST) | Technical report. `speech-to-speech` (simultaneous S2S translation). |
| 46 | 210 | `2612.28729` | Duplex-Qwen3-4B (full-duplex turn-taking LM) | SCA scope exception (user 2026-12-26): the page must state that no speech is generated or evaluated (§7). |
| 47 | 211 | `2612.29967` | PromptDub (multimodal director prompts for dubbing) | SLT 2026 pending sentence ("Accepted/presented at IEEE SLT 2026"). |
| 47 | 212 | `2612.33294` | PATHOS-TTS (path-specific causal emotion editing) | AAAI 2027 pending sentence. |
| 47 | 213 | `2612.34401` | Low-latency Uzbek VITS for telephony | Same two lead authors as #175 `2612.07608`. |
| 47 | 214 | `2612.35814` | LRAC 2.0 baseline systems | Cisco. `task: [codec]`. Distinct from LRAC 2025 baselines `2510.00264` and description `2510.23312`; link if cited. |
| 47 | 215 | `2612.30247` | Conversational multi-talker S2ST | ICLR 2027 pending sentence (page-1 header; unverifiable). Amazon. `speech-to-speech` (S2S translation). |
| 48 | 216 | `2612.36528` | CueDuet (paralinguistic-aware spoken dialogue distillation) | ICLR 2027 pending sentence (page-1 header). If it cites LLaMA-Omni 2, flag it rather than choosing between `2025.acl-long.912` and `2505.02625` (duplicate decision pending). |
| 48 | 217 | `2612.36760` | FineCtrl-TTS (customer-service TTS evaluation and control) | `task: [TTS, evaluation]`. NTU. |
| 48 | 218 | `2612.36890` | RAPID (relaxed speculative decoding for TTS) | Same group as DELTA-TTS `2607.04140` (4 of 5). |
| 48 | 219 | `2612.37696` | LAST (unified VC and speaker anonymization across languages) | AAAI 2027 pending sentence. `task: [VC]`; same six authors as Zero-VC `2606.20218`. Apply the `multilingual-tts` rule only to TTS output. |
| 48 | 220 | `2612.38256` | Agreeing on Allocation (selective adaptation for frozen codecs) | ICLR 2027 pending sentence. Scope settled at pre-flight: in scope (changes reconstruction, speech PESQ and a listening study), unlike rejected `2610.20471`. `task: [codec]`. |
| 49 | 221 | `2612.38581` | ExpCritic (expressiveness judge model) | `task: [TTS, evaluation]`; `evaluation-metrics` if validated against humans. Overlap Qwen-Audio-3.0-TTS `2607.23938` (5 of 9). |
| 49 | 222 | `2612.38633` | VOX (language models speak in waveforms) | Independent researcher and Microsoft. |
| 49 | 223 | `2612.38755` | LeanTTS (compact streaming zero-shot TTS) | IOA, Chinese Academy of Sciences. |
| 49 | 224 | `2612.38790` | Caesura 1.3 (Kazakh, Russian, code-switched) | Companion of #171 `2612.05410`. Apply the `multilingual-tts` rule (Kazakh, Russian, code-switched). |
| 49 | 225 | `2612.39974` | SpeechReader (text LLMs read and write speech via SpectroText) | Scope settled at pre-flight: the decoder synthesizes speech and editing and voice cloning are evaluated (Seed-TTS-eval WER). Overlap VoiceCraft `2403.16973`. |

## Pre-flighted queue: batches 32-37 (2026-12-26)

Queue order from `scripts/ingest/ingest_queue.py --from 2026-10-01 --to 2026-12-31 --extra 2609.26255 2612.28076`, #134-#164
(queue positions 1-31; the two Q3 late additions sort first by date). Same checks as batches 26-31:
- whole-corpus title dedup (only generic "Technical Report" and PromptTTS `2211.12171` title matches, all distinct papers);
- an author screen against ingested records (overlaps compared system by system; all are distinct papers);
- page 1 of every PDF read with `pypdfium2`;
- a citing-page grep under each ID and any arXiv twin (no page cites any of the thirty-one);
- all thirty-one are parsed;
- review-queue decisions checked (`2611.24993`, `2610.01012`, `2612.28076` accepted in triage).

Venue pass:
- **Q3 late additions:** SceneTTS-Bench `2609.26255` (arXiv 2026-08-13) and Text Judges `2612.28076` (arXiv 2026-08-27;
  harvested by the 2026-12-26 cs.CL top-up, which selects by OAI datestamp, so `ingest_queue.py` did not list it in the Q4
  window). Both keep their Q3 dates on the page and join the later reintegration pass (BACKLOG "Late additions to closed quarters").
- **IEEE journals (Crossref verified, year only; StellarTTS precedent, as AKDQ `2610.39885`):** TASLP `2611.22593`
  (`10.1109/taslpro.2026.3751937`) and SPL `2611.25569` (`10.1109/lsp.2026.3754950`). Preprint card, `url_peer_reviewed` set,
  one italic note after the abstract (wording as `2610.20181`). `published_date` stays on arXiv until the user reads the
  Early Access dates on IEEE Xplore; either date is in Q4, so this is queued, not blocking.
- **Switched already (2026-12-18/19):** Basque SLM `2610.36911` (IberSPEECH, card `IberSPEECH · 2026 · Conference`) and
  Watch Your Speech `2610.01012` (BMVC, card `BMVC · 2026 · Conference`): primary `paper.md` is the proceedings parse,
  `preprint/` is context only; `[→ Paper]` plus `[→ Preprint]` arXiv; no italic note.
- **Pending acceptances (arXiv date plus "The authors state that the paper is accepted to X; this page summarizes the arXiv
  preprint."):** IEEE SLT 2026 `2611.29557`, `2611.36921`, `2611.36104` (page 1: "Author's version of the paper accepted at
  the 2026 IEEE Spoken Language Technology Workshop (SLT)"; none on Crossref yet); Findings of EACL 2027 `2611.30927`;
  NLPCC 2026 `2612.28076` (not on Crossref; unverifiable, so it stays on the arXiv date, NCMMSC precedent `2607.17615`).
- **Not acceptances (preprints, no sentence):** "submitted to the ACM MM 2026 Dataset Track" (`2609.26255`; no Crossref
  record), "Prepared for IEEE SLT 2026" (`2612.31279`), "Submitted to ICASSP 2027" (`2611.24094`, `2611.24125`,
  `2611.28290`), "Submitted to Interspeech 2026" (`2611.35127`; absent from the full Interspeech 2026 proceedings index,
  1,367 papers), "Submitted to Computer Speech & Language" (`2611.36516`), and the AAAI 2027 copyright line on page 1 of
  `2611.27601` with no acceptance statement (submission template, `2609.14817` precedent).
- **Version date:** TTS-Q `2610.12474` is ingested from v3 (2026-10-20; v1 2026-08-11), so it is Q4.
- **Scope:** accepted in triage (tell the agent not to stop on scope): `2611.24993` (survey template; the synthesis half
  reviews TTS/VC technically), `2610.01012` (lip/video-to-speech standing rule), `2612.28076` (evaluation insight for
  speech judging). None of the three open scope checks (`2612.38256`, `2612.25816`, `2612.39974`) is in this slice.

Author-overlap notes name papers with a page that share several authors. They are not affiliation claims, so verify against
the PDF, and link them only if the paper cites them.

| Batch | # | ID | Paper | Paper-specific note |
|---|---|---|---|---|
| 32 | 134 | `2609.26255` | SceneTTS-Bench (scene-level TTS benchmark for drama dubbing) | Q3 late addition, dated 2026-08-13. Preprint card (ACM MM submission only). `task: [TTS, evaluation]`. Organization: page-1 footnote names Beijing DeepLogic Intelligence Technology (verify). Author overlap with `2605.27383` (5 of 6) and `interspeech-2026-1227`. |
| 32 | 135 | `2612.28076` | Text Judges Can't Hear (text-only LLM judges miss prosody) | Q3 late addition, dated 2026-08-27. Accepted in triage: do not stop on scope. NLPCC 2026 pending sentence. TTS used to build the contrast sets and the judged LLMs earn no concepts; `subjective-evaluation` only if real listeners rate audio. |
| 32 | 136 | `2610.12474` | TTS-Q (speaker-aware post-training quantization of TTS DiTs) | v3 source (2026-10-20). Link the PTQ paper `2609.28974` only if cited. |
| 32 | 137 | `2612.31279` | G2P frontends and TTS for six languages of Nepal | "Prepared for SLT" is not an acceptance. Apply the `multilingual-tts` rule (one system across languages versus per-language models). |
| 32 | 138 | `2611.19832` | ProTTS (prominence-aware TTS with word-stress discovery) | none |
| 33 | 139 | `2611.20254` | VoxMel TTS technical report | Technical report (preprint card). Author overlap with HoliDubber `2606.09098` (6 of 9). |
| 33 | 140 | `2611.22593` | High-fidelity binarized neural vocoder (IEEE TASLP) | IEEE preprint page: `url_peer_reviewed` `https://doi.org/10.1109/TASLPRO.2026.3751937` and the italic note. Same group as RNDVoC `2507.20731`, BridgeVoC `2511.07116` and `2603.08574`. |
| 33 | 141 | `2610.36911` | Developing a speech LM for Basque (IberSPEECH 2026) | Switched (see above). Scope settled: generates spoken responses (WER, UTMOS). |
| 33 | 142 | `2611.24094` | 21Codec (decoder-side speaker control for streaming TTS) | Submitted to ICASSP 2027 (preprint). `task: [codec, TTS]`. Apply the disentanglement rule to the adversarial speaker removal. |
| 33 | 143 | `2611.24125` | Location Matters (layer-wise prompt conditioning, voice/style disentanglement) | Submitted to ICASSP 2027 (preprint). Apply the disentanglement rule (explicit mechanism plus ablation). |
| 34 | 144 | `2611.24993` | The landscape of AI speech generation and deepfake detection | Survey template (`## Scope and Coverage`, tag `survey`). Accepted in triage. Single author (Simon King); page 1 gives the University of Edinburgh (CSTR) and calls the report the author's independent opinion. |
| 34 | 145 | `2611.25569` | UMelCodec (ultra-low-bitrate mel-domain codec, IEEE SPL) | IEEE preprint page: `url_peer_reviewed` `https://doi.org/10.1109/LSP.2026.3754950` and the italic note. `task: [codec]`. Same group as `2605.25669` and `2606.05876`. |
| 34 | 146 | `2611.27214` | EAF-TTS (codec-latent coordinates for flow TTS) | Organization: AI Lab, Country Garden Services Group, with Tongji University. Page 1 says UTMOS is an automatic proxy, not human evaluation. |
| 34 | 147 | `2611.27601` | PromptTTSD (controllable text-to-spoken-dialogue synthesis, PromptDialog dataset) | AAAI template line only: preprint, no sentence. A different system from PromptTTS `2211.12171`; link it only if cited. |
| 34 | 148 | `2611.28290` | Preserving prosody in speaker anonymization | Submitted to ICASSP 2027 (preprint). Apply the VC rule. Same two authors as `2606.00407`. `subjective-evaluation` only if the perception tests use real listeners. |
| 35 | 149 | `2611.29226` | Tenlai-TTS 2.0 (continuous-latent LLM TTS, end-to-end training) | Six of seven authors shared with `2606.09234` (end-to-end discrete-token LLM TTS), a different system; link it if cited. |
| 35 | 150 | `2610.01012` | Watch Your Speech (text-aware video-to-speech, BMVC 2026) | Switched (see above). Accepted in triage under the lip/video-to-speech rule; tag `TTS`. |
| 35 | 151 | `2611.29557` | S2SCORE (textless S2ST evaluation metric) | SLT 2026 pending sentence. `task: [SCA, evaluation]`; `speech-to-speech` (S2S translation). Same three authors as `2601.16023`. |
| 35 | 152 | `2611.30723` | BiSAT (bidirectionally aligned semantic-acoustic tokenizer) | `task: [codec, TTS]`. |
| 35 | 153 | `2611.13614` | Emilia2 (controllable long-form speech dataset) | Dataset paper. Apply the `multilingual-tts` rule only to a system the paper trains. Author overlap with NV-Bench `2603.15352` and VoxSafeBench `2604.14548`. |
| 36 | 154 | `2611.33937` | InstructTTS-OPD (on-policy distillation for instruction-following TTS) | Author overlap with Route-DMD `2611.08011`, GROW `2608.03215` and ReStyle-TTS `2601.03632`. |
| 36 | 155 | `2611.34241` | TigerTTS (draft-guided multi-frame parallel token LM) | none |
| 36 | 156 | `2611.35127` | Spectral boundary failures in voiceless obstruents across neural TTS | Preprint (not in Interspeech 2026). `task: [TTS, evaluation]`. |
| 36 | 157 | `2611.36091` | TAPD (TTS-guided acoustic policy distillation for speech LMs) | SCA. Same three authors as CoSTA `2610.21143`. |
| 36 | 158 | `2611.36094` | Codec training with implicit bandwidth extension | none |
| 37 | 159 | `2611.36104` | Prominence and boundary strength modulation in speech synthesis | SLT 2026 pending sentence (IEEE post-print, page 1). Same six authors as `2026.lrec-1.437`; link it if cited. |
| 37 | 160 | `2611.36516` | Evaluation study of consonants in synthetic speech | Submitted to CSL (preprint). `task: [TTS, evaluation]`. |
| 37 | 161 | `2611.30927` | SpeechSplice (pronunciation control by encoder hidden-state replacement) | Findings of EACL 2027 pending sentence. |
| 37 | 162 | `2611.36921` | WaveRVQ (waveform-domain iterative RVQ codec) | SLT 2026 pending sentence. `task: [codec]`. Same six authors as Bagpiper-TTS `2606.22811`. |
| 37 | 163 | `2611.37197` | Spoken-written vocabulary gap in Japanese TTS (ruby-guided synthesis) | Same three authors as `2609.30773`. |
| 37 | 164 | `2611.29455` | PAWP-TTS (compact bilingual English-Nepali TTS) | Apply the `multilingual-tts` rule (bilingual and code-mixed output). |

## Pre-flighted queue: batches 26-31 (2026-12-24)

Queue order from `scripts/ingest/ingest_queue.py --from 2026-10-01 --to 2026-12-31`, #104-#133 (queue positions 1-30
after #64-#103). Same checks as batches 24-25:
- whole-corpus title dedup;
- an author screen against ingested records (overlaps compared system by system; all are distinct papers);
- page 1 of every PDF read with `pypdfium2`;
- a citing-page grep under each ID and any arXiv twin (no page cites any of the thirty);
- all thirty are parsed;
- review-queue decisions checked.

Venue pass:
- **ACM MM 2026 (three papers: `2607.15755`, `2607.24430`, `2607.26541`):**
  - Verified on Crossref (Proceedings of the 34th ACM International Conference on Multimedia, published 2026-11-09, which matches `published_date`). DOIs are already in `url_peer_reviewed`.
  - Page 1 of each arXiv PDF is the ACM camera-ready (copyright block, ISBN and the "ACM Reference Format" proceedings citation). The camera-ready rule therefore applies, as for ICML: present the page as the ACM MM version.
  - Frontmatter: `venue: ACM MM`, `venue_type: conference`, `url` set to the DOI, `url_preprint` set to arXiv.
  - Card `ACM MM · 2026 · Conference` with `[→ Paper]` (DOI) and `[→ Preprint]` (arXiv). No italic note.
- **WIFS 2026 `2611.04511`:** a pending acceptance, with no Crossref record. Keep the preprint card and arXiv date, and end Field Significance with: "The authors state that the paper is accepted to WIFS 2026; this page summarizes the arXiv preprint."
- **arXiv twins set as `url_preprint`:**
  - `2026.findings-aacl.121` -> 2612.21810
  - `2026.findings-aacl.78` -> 2606.23139 (a June preprint that is not in the corpus)
  - `2026.multilll-1.6` -> 2610.14826 (that arXiv record is already rejected as `is_duplicate` of the Anthology record)
- **No twin found:** `2026.trustaudio-1.5`.
- **Not acceptances:** "Submitted to ICASSP 2027" (`2611.06010`), "Submitted to IEEE TASLP" (`2611.11179`, page-1 IEEE submission notice), "Submitted to ACL ARR" (`2611.19030`) and "work in progress" (`2611.06403`). All stay preprints.
- **`2612.02468`:** the ID prefix is December, but the arXiv API gives v1 on 2026-11-04, which matches `published_date`.
- **Scope:**
  - Accepted in human triage (`raw/review_queue.md`; tell the agent not to stop on scope): `2026.findings-aacl.121`, `2026.findings-aacl.78`, `2607.26541` and `2611.12501`.
  - `2026.trustaudio-1.5` is a listener study judging synthetic Arabic speech. This is the "listener studies evaluating TTS output itself" accept (2026-11-01).
- **Candidate concepts:** `2026.findings-aacl.78` and `2611.08251` are speech-editing papers. `speech-editing` is a BACKLOG candidate, not a slug: add no new slug or tag, and record the paper IDs under the BACKLOG candidate at ingest.

Author-overlap notes name papers with a page that share several authors. They are not affiliation claims, so verify against the PDF, and link them only if the paper cites them.

| Batch | # | ID | Paper | Paper-specific note |
|---|---|---|---|---|
| 26 | 104 | `2611.04282` | TTSonic (composable, controllable speech generation) | Check the record's `VC` tag against the VC rule. Organization: check page 1 (the demo is on bytedance.github.io). |
| 26 | 105 | `2611.04511` | Detector-guided vocoder training for adversarial TTS | WIFS 2026 pending acceptance: preprint card plus the sentence above. |
| 26 | 106 | `2611.06010` | Holistic parallel supervision for expressive S2ST | Submitted to ICASSP 2027 (preprint). `speech-to-speech` (S2S translation). Author overlap with TRACE-EVC `2607.03666` and `2608.27848`. |
| 26 | 107 | `2611.06403` | Ruby-OPD (on-policy distillation for pronunciation in flow-matching TTS) | Work in progress (preprint). Author overlap with E3-System `2610.12993`. |
| 26 | 108 | `2611.06982` | Speculative listening for chunk-interleaved full-duplex SLMs | Author overlap with SimulS2ST-Omni `2607.19810` and `2609.36951`. |
| 27 | 109 | `2612.02468` | Swarlekha (Chatterbox adapted for Nepali) | Single-language adaptation does not earn `multilingual-tts`. Zero-shot cloning is TTS, not `VC`. |
| 27 | 110 | `2611.08011` | Route-DMD (task-routed distribution matching distillation) | Author overlap with AuK `2609.08936`, GROW `2608.03215`, UltraVoice `2510.22588` and VoxCanvas (#113). |
| 27 | 111 | `2026.findings-aacl.121` | BAEmpEval (LALMs judging empathetic spoken responses) | Card `IJCNLP-AACL 2026 (Findings) · 2026 · Conference` plus `[→ Preprint]` 2612.21810. Accepted in triage (speaking-style exception). The judged LALMs earn no concepts. |
| 27 | 112 | `2026.findings-aacl.78` | Audio editing survey | Survey template (`## Scope and Coverage`, tag `survey`). Card `IJCNLP-AACL 2026 (Findings) · 2026 · Conference` plus `[→ Preprint]` 2606.23139. Accepted in triage. `speech-editing` goes to the BACKLOG candidate only. |
| 27 | 113 | `2611.08251` | VoxCanvas-41M (instruction-based speech editing dataset) | `speech-editing` goes to the BACKLOG candidate only. Author overlap with AuK `2609.08936` and UltraVoice `2510.22588`. |
| 28 | 114 | `2611.09057` | Real-time short-response selection for spoken dialogue | SCA. |
| 28 | 115 | `2611.10162` | M5-TTS (mini-scale multilingual, multi-dialect TTS LM with MTP) | Apply the `multilingual-tts` rule to the evaluated languages. Author overlap with FlashTTS `2606.09141`, X-Pred MeanFlow `2609.12728`, OmniCodec `2603.20638` and others. |
| 28 | 116 | `2611.11179` | Guidance at pure noise erodes speaker similarity (few-step flow-matching TTS) | Submitted to TASLP (preprint). |
| 28 | 117 | `2026.multilll-1.6` | Cross-lingual TTS benchmark for Indian languages | Card `MultiLLL 2026 · 2026 · Workshop` plus `[→ Preprint]` 2610.14826. `task: [TTS, evaluation]`. Author overlap with Pixel-TTS `2606.14750` and `2606.06740`. |
| 28 | 118 | `2607.15755` | AuEmoChat (authentic emotion in conversational speech synthesis) | ACM MM camera-ready card (above). Author overlap with Chain-Talker `2025.findings-acl.101` and `2509.06074`. |
| 29 | 119 | `2607.24430` | Let Me Look at You (facial expression for conversational TTS) | ACM MM camera-ready card. Author overlap with UniTalker `2508.04585` and Chain-Talker `2025.findings-acl.101`. |
| 29 | 120 | `2607.26541` | Prosody-driven jailbreaks in audio LLMs | ACM MM camera-ready card. Accepted in triage: do not stop on scope. The TTS used to build stimuli earns no TTS concepts. |
| 29 | 121 | `2611.12406` | REAL (evidence-linked lifelikeness reward model) | `task: [evaluation, TTS]`. Author overlap with GOAT-SLM `2507.18119`. |
| 29 | 122 | `2611.12501` | Text grouping in long-form simultaneous speech translation | Accepted in triage (`2506.04077` shape). XTTS-v2, Piper and CosyVoice 3 are scored systems and earn none of their concepts. |
| 29 | 123 | `2026.trustaudio-1.5` | Human perception of Arabic fake audio | Card `TrustAudio 2026 · 2026 · Workshop`; no arXiv twin. `subjective-evaluation` only if real listeners rate the audio. |
| 30 | 124 | `2611.10035` | Ninada (split-graph VITS streaming, twelve scripts) | Single author. Apply the `multilingual-tts` rule. |
| 30 | 125 | `2611.13811` | Antalia-2 Mini (7.6M-parameter Turkish TTS trained on synthetic speech) | Technical report (preprint card). |
| 30 | 126 | `2611.13875` | DialInstruct-TTS (multi-turn interactive expressive TTS) | Same three authors as `2605.25504` and `2608.00998`. |
| 30 | 127 | `2611.14043` | ESDCodec (ultra-low-bitrate codec, semantic disentanglement) | `task: [codec]`. Apply the disentanglement rule (explicit mechanism plus ablation). Organization: WeChat. |
| 30 | 128 | `2611.14774` | Data-efficient LLM adaptation to full-duplex spoken dialogue | SCA. |
| 31 | 129 | `2611.15464` | RSE-TTS (shared text-aware reference encoding) | none |
| 31 | 130 | `2611.16525` | ZONOS3-Mini technical report | Same four authors as ZONOS2 `2606.24320`, which has a page. This is a separate system and gets a separate page; link ZONOS2 if cited. Organization: Zyphra. |
| 31 | 131 | `2611.19030` | Speaker diversity in instruction-guided TTS | Submitted to ACL ARR (preprint). `task: [TTS, evaluation]`. Author overlap with `2603.20743`, `2609.24163`, `2610.09831` and `2509.13989`. |
| 31 | 132 | `2611.19145` | Cross-token transfer for data-efficient non-verbal TTS | Organization: Meta. Author overlap with `2604.08709`. |
| 31 | 133 | `2611.19787` | Rethinking post-training for expressive zero-shot TTS | Author overlap with Interactive TTS `2609.25707` and From Script to Drama `2609.33362`. |

## Pre-flighted queue: batches 24-25 (2026-12-24)

Queue order from `scripts/ingest/ingest_queue.py --from 2026-10-01 --to 2026-12-31`, #94-#103 (queue positions 1-10
after #64-#93). Same checks as batches 20-23. Whole-corpus title dedup: no match. Full-name author screen: same-group papers only. Page 1 of every PDF was read with
`pypdfium2`. arXiv twin search: no other versions. The citing-page grep under each ID (and `2609.14666`) found no page citing any of them. All are parsed, and none
passed through the review queue.

Venue pass:
- `2610.39885` AKDQ: the IEEE SPL acceptance is verified on Crossref (`10.1109/lsp.2026.3744302`, year only). The IEEE PDF is not retrievable, so it follows the TASLP
  precedent (`2610.20181`): preprint card, `url_peer_reviewed` set, plus one italic note. `published_date` stays 2026-10-29 (arXiv)
  until the Early Access date is read on IEEE Xplore. Either date is in Q4, so this is queued for the user, not blocking.
- `2607.23811`: the comment "11 pages, ICASSP" has no proceedings record (no Crossref match; the PDF is an 11-page Apple
  technical report with no venue notice), so it is treated as a submission. Preprint, v3 date.
- `2610.39427` ("Submitted to ICASSP 2027"), `2610.40505` ("Under review") and `2611.00690` ("Working in progress"): preprints.
- `2026.mint-1.6`: MINT 2026 workshop, with the arXiv twin `2609.14666` already in `url_preprint`.
- Scope: `2026.mint-1.6` (VAP turn-taking with visual cues) and `2611.02602` (prosody in ASR encoders for end-of-turn
  detection) follow the turn-taking precedent (`interspeech-2025-2660`, `2601.13835`, `2509.20410`), so both stay in as SCA.

| Batch | # | ID | Paper | Paper-specific note |
|---|---|---|---|---|
| 24 | 94 | `2610.38384` | Irish pronunciation-supervised TTS | Single author; page-1 affiliation "Laneguage". Card `Preprint`. |
| 24 | 95 | `2026.mint-1.6` | Multimodal turn-taking cues with VAP | Card `MINT 2026 · 2026 · Workshop` plus `[→ Preprint]` 2609.14666. Link the Triadic VAP page `interspeech-2025-2660` and `2601.13835` only if cited. |
| 24 | 96 | `2610.39427` | EmpDPO | Submitted to ICASSP 2027 (preprint). Same group as VoiceDesigner `2608.13613`: link it only if cited. |
| 24 | 97 | `2610.39885` | AKDQ | IEEE SPL: preprint card, `url_peer_reviewed`, and the italic note "A [peer-reviewed version](https://doi.org/10.1109/LSP.2026.3744302) appeared in IEEE Signal Processing Letters. This page, including its metrics and claims, summarizes the arXiv preprint." Same group as many codec pages (VoCodec, PACodec, CFMDCTCodec): link only if cited. |
| 24 | 98 | `2610.40372` | Audio-prompt selection for zero-shot TTS | Same authors as `2604.10580`: link only if cited. |
| 25 | 99 | `2610.40505` | Interpretable acoustic features in AR voice-cloning TTS | An interpretability study: the analysed models earn no architecture slugs. Same group as ParaSpeechCaps `2025.emnlp-main.180` and VoiceCraft-X `2511.12347`: link only if cited. |
| 25 | 100 | `2611.00690` | Timeline-preserving S2ST | `speech-to-speech` (S2S translation). Same group as VoiceStar and CtrlSpeech: link only if cited. |
| 25 | 101 | `2611.03718` | NepTTS-Bench / NepaliMOS | `task: [TTS, evaluation]`; a benchmark plus MOS predictor. Scored systems earn none of their concepts. |
| 25 | 102 | `2607.23811` | Decoupled temporal-depth DiT (Apple) | Preprint (v3). Organization Apple. |
| 25 | 103 | `2611.02602` | Prosody in ASR encoders for end-of-turn detection | SCA (turn-taking precedent). Organization Uniphore. Whisper-type encoders never earn `self-supervised-speech`. |

## Pre-flighted queue: batches 20-23 (2026-12-24)

Queue order from `scripts/ingest/ingest_queue.py --from 2026-10-01 --to 2026-12-31`, #74-#93 (queue positions 11-30
after batches 18-19). Same checks as batches 18-19: whole-corpus title dedup plus full-name author screen (overlaps
compared system by system; all distinct papers), page 1 of every PDF read with `pypdfium2`, citing-page grep under the
canonical ID and any arXiv twin, all parsed, review-queue decisions checked.

Venue pass:
- **arXiv twins set as `url_preprint` for five ACL records:**
  - `2026.findings-emnlp.1437` -> 2609.13076
  - `.2182` -> 2605.13841 (arXiv v3 adds three authors after the ten in the Anthology list)
  - `.2270` -> 2609.09719 (Anthology "Tony Woo" = arXiv "Sang Hoon Woo", as for DuplexGen)
  - `.254` -> 2610.26252
  - `.997` -> 2605.27840
- **No twin found for:** `.2130`, `.296`, `2026.salma-1.1`, `2026.salma-1.9`, `2026.winlp-main.7`. The search used title words plus first-author surname, then looser title-only queries.
- **Basque SLM `2610.36911` (IberSPEECH 2026, Crossref `10.21437/iberspeech.2026-55`, "Pre-flight venue findings"):** switched to the ISCA archive version with `use_peer_reviewed.py --apply` and re-parsed; page 1 carries the IberSPEECH 2026 notice.
  - It is now dated 2026-11-18, so it left this slice; DRC-TTS `2610.38316` took position #93.
  - Basque SLM's pre-flight is done, and it comes up at its own queue position: card `IberSPEECH · 2026 · Conference`, `[→ Paper]` ISCA, `[→ Preprint]` arXiv.
  - Scope: the paper generates spoken responses (WER, UTMOS), so it is not the text-output speech-LM reject.
- **DuraS2ST `2609.33742`** was switched to `2026.emnlp-main.1525` on 2026-12-01 and re-parsed from the EMNLP PDF on 2026-12-18 (page 1 confirmed); page ID stays `2609.33742`.

Citing pages: `2609.34648` lists dots.tts.edit `2608.02673` in `related_papers` (becomes a live link at ingest); nothing
else cites any of the twenty or their twins. Author-overlap notes below name papers with a page that share several authors;
they are not affiliation claims (verify against the PDF), so link them only if the paper cites them.

| Batch | # | ID | Paper | Paper-specific note |
|---|---|---|---|---|
| 20 | 74 | `2026.findings-emnlp.1437` | MP-Bench (multiparty voice-agent benchmark) | Card `EMNLP 2026 (Findings) · 2026 · Conference`, `[→ Preprint]` 2609.13076. Author overlap with Full-Duplex-Bench v1.5 `2507.23159`, v2 `2510.07838` and the SLM survey `2504.08528` (have pages); link only if cited. |
| 20 | 75 | `2026.findings-emnlp.2130` | Listening to the Slides (multimodal LLM speech inpainting) | Card `EMNLP 2026 (Findings) · 2026 · Conference`; no arXiv twin. |
| 20 | 76 | `2026.findings-emnlp.2182` | EVA-Bench (end-to-end voice-agent evaluation) | Card `EMNLP 2026 (Findings) · 2026 · Conference`, `[→ Preprint]` 2605.13841. Author overlap with `2608.09930` (has a page); link only if cited. |
| 20 | 77 | `2026.findings-emnlp.2270` | StreamAlign (streaming text-aligned speech tokenization) | Card `EMNLP 2026 (Findings) · 2026 · Conference`, `[→ Preprint]` 2609.09719. Same authors as DuplexGen `2026.emnlp-main.2618` (#64, ingested first) and overlapping with Behavior-SD `2025.naacl-long.484`; link only if cited. |
| 20 | 78 | `2026.findings-emnlp.254` | SEAM (spectral embedding alignment and merging, low-resource TTS) | Card `EMNLP 2026 (Findings) · 2026 · Conference`, `[→ Preprint]` 2610.26252. |
| 21 | 79 | `2026.findings-emnlp.296` | S2M-Inject (speech-prompted voice cloning for music generation) | Card `EMNLP 2026 (Findings) · 2026 · Conference`; no arXiv twin. Author overlap with UniSonate `2604.22209` and `2606.07015` (have pages); link only if cited. |
| 21 | 80 | `2026.findings-emnlp.997` | LoSATok (low-dimensional semantic-acoustic tokenizer) | Card `EMNLP 2026 (Findings) · 2026 · Conference`, `[→ Preprint]` 2605.27840. Accepted in the review queue on the DashengTokenizer test (Table 4 speech reconstruction against DAC and others, LibriTTS TTS): do not stop on scope; speech-side tags only. Same author list as UniSRCodec `2601.02776`, overlap with VoxCPM `2509.24650` (have pages); link only if cited. |
| 21 | 81 | `2609.33742` | DuraS2ST (duration-aligned S2ST) | Summarize the EMNLP version (parse is the Anthology PDF). Card `EMNLP · 2026 · Conference`, `[→ Paper]` `2026.emnlp-main.1525`, `[→ Preprint]` 2609.33742; no italic note. |
| 21 | 82 | `2610.34408` | LeanTTS | none |
| 21 | 83 | `2610.34688` | STIA (speaker impersonation by speech-token inversion) | Cites SpInv `2607.16870` as [4] (has a page, same group): link it. Check the `VC` record tag against the VC rule (the attack synthesizes attacker-chosen text from leaked representations). |
| 22 | 84 | `2610.34807` | ImageTTS (image DiT repurposed for TTS) | Author overlap with SpeechEdit `2601.12480` (has a page); link only if cited. |
| 22 | 85 | `2610.35008` | Persona-line conflict in chain-of-thought TTS | "Submitted to ICASSP 2027" is not an acceptance. Same two authors as `2608.31035` (has a page); link only if cited. |
| 22 | 86 | `2610.36126` | ConformalMOS | none |
| 22 | 87 | `2610.37912` | Segmental accent evaluation beyond speaker similarity | Author overlap with AccentBox `2409.09098`, `interspeech-2025-2283`, `interspeech-2026-2749`, `2601.19786` (have pages); link only if cited. |
| 22 | 88 | `2026.salma-1.1` | TurnStyle (style-prompt suggestion for instruction TTS) | Card `SALMA 2026 · 2026 · Workshop`; no arXiv twin. |
| 23 | 89 | `2026.salma-1.9` | Am I Audible Now? (prosody in neural audio codecs) | Card `SALMA 2026 · 2026 · Workshop`; no arXiv twin. |
| 23 | 90 | `2026.winlp-main.7` | AmhTTS (Amharic TTS) | Card `WiNLP 2026 · 2026 · Workshop`; no arXiv twin. |
| 23 | 91 | `2608.02673` | dots.tts.edit | Parse is v4 (2026-10-28, the canonical date). Cites dots.tts `2606.07080` (Lian et al., 2026; has a page): link it. Author overlap with HoliTok `2605.29948`; link only if cited. |
| 23 | 92 | `2610.29123` | Character-level prosody control for Mandarin TTS | "under review" is not an acceptance. |
| 23 | 93 | `2610.38316` | DRC-TTS (dual-resolution codec TTS for Malay) | Same two authors as `2604.12438` (has a page); link only if cited. |

## Session Log

**2026-12-26 wrap-up (fetch session, no ingestion):** arXiv fetch-coverage rules adopted (user): two dates per source, fetched through and settled through (covered by a run at least 14 days later); each fetch starts after settled through; closing re-fetch at quarter close (`docs/fetch.md`, protocol section 10 step 4, `STATUS.md` table). Runs: Q3 recheck 2026-08-10..08-19 and 2026-12-04..12-23, both arXiv sources; 30 new records, 20 accepted by the filter, 4 reviewed by the user (3 accepted: Text Judges Can't Hear, Duplex-Qwen3-4B as an SCA scope exception, I, ERICA; RAPM rejected), 6 rejected (incl. `2612.28111`, duplicate of `interspeech-2026-0796`, now linked as its preprint). Two late announcements caught: SceneTTS-Bench `2609.26255` (Q3 late addition, later reintegration pass) and I, ERICA `2612.41148`. Fetched through 2026-12-23, settled through 2026-12-12. `download_pdfs.py` contact moved to `SPEECH_WIKI_CONTACT`; 23 downloaded and parsed. Q4 queue 92 accepted.

**2026-12-25 wrap-up:** 30 pages over 2026-12-24/25 (batches 26-31, #104-#133), Q4 at 169 ingested and 69 accepted, corpus 1,616 pages; verification queue resolved (22 rows in seven grouped decisions); `zero-shot-tts` rule clarified; STATUS updated; `work/ingest` merged to main in both repos. Site bumped to content `d29989e` (site `0bdacb0`); Pages deploy succeeded, new and edited pages return 200.

**2026-12-24 wrap-up:** the 2026-12-23 session ended after pre-flighting batches 18-19 without a wrap-up (connection dropped; state recovered from the repos and the transcript, nothing lost). Verification queue resolved (8 items, two page edits); STATUS updated; `work/ingest` merged to main in both repos. Site bumped to content `d14bed1` (site `f1c2455`); Pages deploy succeeded, new and edited pages return 200.

**2026-12-21 wrap-up:** 35 pages today (batches 6-11, R1-R2, #31-#33), Q4 at 69 ingested and 169 accepted, corpus 1,516 pages; verification queue resolved (10 items); disentanglement rule extended; STATUS updated; `work/ingest` merged to main in both repos. Site bumped to content `b6cde66` (site `7d99ef2`); Pages deploy succeeded, new pages return 200.

**2026-12-26 wrap-up:** 32 pages today (batches 32-37 and #165), Q4 at 199 ingested and 60 accepted, corpus 1,648 pages; verification queue resolved (15 rows in six grouped decisions: `evaluation-metrics` dropped from `2611.33937`, `self-supervised-speech` dropped from `2611.30723`, Emilia2 `2611.13614` architecture +`diffusion` and significance lowered to moderate); two rules added to `docs/ingest-protocol.md` and the standing block; continuous-latent autoregressive TTS candidate added to BACKLOG; STATUS updated; `work/ingest` merged to main in both repos. Site bumped to content `b8b9dc5` (site `17cfb0d`); Pages deploy succeeded, new pages return 200.

### 2026-12-28: verification queue resolved (20 rows, #196-#225)

Decided with the user in five groups of similar calls; every recommendation accepted, so no page edits. (1) Significance levels: LISTEN `2612.20609`, Fish Audio Realtime1-Mini `2612.21664`, COMUS `2612.30247`, ExpCritic `2612.38581` and VOX `2612.38633` stay `moderate`; SpeechReader `2612.39974` stays `high` (a new, broadly evaluated interface, despite TTS quality below dedicated systems). (2) `spoken-language-model`: an adapted LLM that takes in speech earns the slug even when it only judges (LISTEN, ExpCritic, matching SpeechJudge and GSRM); a frozen text LLM reading a text rendering of speech does not (SpeechReader); Duplex-Qwen3-4B `2612.28729` keeps it until the `turn-taking` gate. (3) Architecture-derived tags: EchoSeal `2612.21367` keeps `gan-vocoder`/`diffusion-tts` (adapters inside frozen vocoders), SpeechReader keeps `gan-vocoder` (BigVGAN-v2 fine-tuned with GAN losses), ExpCritic keeps `autoregressive-codec-tts`; VOX keeps and LeanTTS `2612.38755` stays without `autoregressive-codec-tts` until the continuous-latent AR gate. (4) Evaluation tags: LIVoice-Simul `2612.26159` and PromptDub `2612.29967` keep `evaluation-metrics` on methodology findings; `2612.14337` keeps `subjective-evaluation`; Fish Audio stays without it (third-party arena votes); Irodori-TTS v5 `2612.20156` keeps `instruction-conditioned-tts` and `prosody-control` (performed, not evaluated). (5) Other: Irodori and the speech-scene joint LM `2611.25503` keep `self-supervised-speech`; `2611.25503` and LAST `2612.37696` keep `disentanglement`; CueDuet `2612.36528` keeps `emotion-synthesis`; VOX keeps `streaming-tts`, Uzbek VITS `2612.34401` stays without it; Fish Audio keeps `speech-to-speech`; Orpheus-Tajik-TTS `2612.20173` keeps `speaker-adaptation` and `fine-tuning`, and `fine-tuning` is to be added to the ingest skill's allowed `related_concepts` list; PATHOS-TTS `2612.33294` keeps its organization and `zero-shot-tts`; LIVoice-Simul's LLaMA-Omni 2 link waits on the LLaMA-Omni2 duplicate decision.

### 2026-12-28: #216-#225 ingested (batches 48-49)

Corpus 1,708 pages; Q4 259 ingested, 0 accepted: every pre-flighted Q4 paper is now ingested. All ten passed (`qc.py` PASS, `numchk.py` 0 unmatched decimals, health check PASS). Main-session hand fix: LeanTTS lost `autoregressive-codec-tts` (single chunk-causal flow model, matching CaDiS). SpeechReader's agent ended on an API error after writing its report; the page was checked by hand. Weekly usage 21% -> 24%; the 5-hour window reset mid-batch.

| # | ID | Main-session notes |
|---|---|---|
| 216 | `2612.36528` CueDuet | Institute of Computing Technology, Chinese Academy of Sciences / University of Chinese Academy of Sciences; ICLR 2027 pending-acceptance sentence. Dual-stream on-policy distillation (cue-weighted text stream, speech stream from an adapted CosyVoice teacher) on Fun-Audio-Chat-8B and MiniCPM-o-4.5. Six-listener pairwise test. `spoken-language-model`, `speech-to-speech`, `emotion-synthesis`, `subjective-evaluation` (four, no padding; `rlhf-speech` excluded: distillation, not RL or preference optimization). `moderate`. Links LLaMA-Omni `2409.06666` (the paper cites only LLaMA-Omni 1). Garbled Table 1 teacher rows resolved from the PDF. Figure 2. |
| 217 | `2612.36760` FineCtrl-TTS | Alibaba Group / Renmin University of China / Tsinghua University / Nanyang Technological University. Customer-service TTS: per-speaker SFT of CosyVoice3-0.5B on style instructions plus inline non-verbal tags, FineCustomer (Chinese, 5.62 h, no release statement) and the ContextualHL protocol (Qwen3.5-Omni-Plus judge), checked by a ten-listener blind ranking. `instruction-conditioned-tts`, `autoregressive-codec-tts`, `fine-tuning`, `evaluation-metrics`, `subjective-evaluation` (five; `flow-matching` kept in `architecture` only, decoder frozen). `moderate`. Docling-garbled Table 1 and 3 rows resolved from the PDF. No non-verbal-event slug exists (gate candidate if it recurs). |
| 218 | `2612.36890` RAPID | Sungkyunkwan University (same group as DELTA-TTS, not cited). KL-bounded relaxed speculative decoding plus target-trajectory drafter distillation on CosyVoice3 0.5B (and IndexTTS2); up to 1.96x speedup; CMOS/SMOS from 30 volunteers. `autoregressive-codec-tts`, `zero-shot-tts`, `subjective-evaluation` (three, no padding). `moderate`. Links SSD `interspeech-2025-2447` and PCG `2511.13732` as baselines. No figure (all plots). |
| 219 | `2612.37696` LAST | The Chinese University of Hong Kong, Shenzhen / Shenzhen Transsion Holdings; AAAI 2027 pending-acceptance sentence. Self-supervised speaker-transformation loop (reflect speaker embedding, re-render, recover) unifying VC and speaker anonymization, English-only training, evaluated on SEED-TTS-Eval, seven unseen languages and VPC 2024; 10-listener SMOS/NMOS. `voice-conversion`, `self-supervised-speech`, `flow-matching` (Seed-VC-style DiT with conditional flow matching, the paper's "diffusion-based"), `gan-vocoder`, `disentanglement`, `subjective-evaluation` (six, at the cap; `multilingual-tts` excluded: English-only training, VC). `moderate`. Links Zero-VC `2606.20218` (cited). Figure 1. |
| 220 | `2612.38256` Agreeing on Allocation | Shanghai Longyuan Technology / Xiangjiang Laboratory; ICLR 2027 pending-acceptance sentence. Post-hoc frame-wise RVQ stage allocation for frozen codecs (DAC, SpeechTokenizer, PhoenixCodec) with first-stage codes as a shared prefix, plus selective deployment with held-out PESQ-drop risk bounds; MUSHRA-style study (35 sessions) on ungated proposals only. `neural-codec`, `subjective-evaluation` (two, no padding). `architecture: []` (codecs frozen, allocator a small CNN; BAMU `2608.08432` precedent). `moderate`. LoRA-vs-Selective gaps checked in the PDF. Figure 1. |
| 221 | `2612.38581` ExpCritic | Tsinghua University / Alibaba Group. Expressiveness judge (LoRA on MiMo-Audio-7B-Instruct, Bradley-Terry head) trained on human labels plus bidirectional synthetic preference pairs (82.25% AUC on ExpCritic-Eval), then used as a GRPO reward for CosyVoice 3; 16-listener A/B win rates 59.2% to 76.5%. `evaluation-metrics`, `rlhf-speech`, `subjective-evaluation`, `autoregressive-codec-tts`, `spoken-language-model`, `multilingual-tts` (six, at the cap; GRPO data ZH/EN, evaluated in ZH, EN and CV3-Eval languages). `moderate`, `[evaluation-contribution]`. Qwen-Audio-3.0-TTS `2607.23938` not linked (not cited; resynthesizer unnamed). Win rates from Figure 3's printed labels. |
| 222 | `2612.38633` VOX | Independent Researcher / Microsoft. Qwen3-4B generating raw 24 kHz waveform in 1,024-sample patches (chunk-wise AR with KV cache, intra-chunk x-prediction flow matching, 24 Hz backbone plus 96 Hz refiner, early-time WavLM alignment, late-time speaker loss); 100K h Emilia; automatic metrics only. `flow-matching`, `autoregressive-codec-tts` (continuous-output AR precedent; bullet says raw waveform patches, not codec tokens), `zero-shot-tts`, `self-supervised-speech` (frozen WavLM-Large target of a representation-alignment loss; BareWave precedent), `streaming-tts` (five). `moderate`. Baseline numbers attributed to WavTTS/BareWave. Figure 1. Continuous-latent AR candidate (BACKLOG). |
| 223 | `2612.38755` LeanTTS | Institute of Acoustics, Chinese Academy of Sciences. 58M chunk-causal flow-matching zero-shot TTS over frozen RedAE latents (FireRedAudio `2608.24168`), English and Mandarin, CPU RTF 0.669, four-step DMD student; automatic metrics only. `flow-matching`, `zero-shot-tts`, `streaming-tts`, `multilingual-tts` (four). Main session removed `autoregressive-codec-tts` (and its bullet): a single chunk-causal flow model with no LM backbone, matching CaDiS `2611.38447`, which does not carry it. `moderate`. Figure 1. Continuous-latent AR candidate (BACKLOG). |
| 224 | `2612.38790` Caesura 1.3 | Manifestro (companion of #171 `2612.05410`). Fine-tuning the English conversational Caesura (prefix LM over Mimi codes) to Kazakh, Russian and code-switched speech (2,003.8 h; 1.3 adds 93.8 h of acted emotion); native-speaker test with 30 listeners, 1,080 ratings. `autoregressive-codec-tts`, `multilingual-tts`, `subjective-evaluation`, `prosody-control`, `emotion-synthesis`, `zero-shot-tts` (six, at the cap; `fine-tuning` dropped for the cap and kept in `training`; `streaming-tts` dropped: start latency timed only). `moderate`, `[engineering-integration]`. |
| 225 | `2612.39974` SpeechReader | The University of Texas at Austin / Meta. Parameter-free encoder writes speech as SpectroText (phones with duration, pitch, loudness, spectral shape); a trained regression decoder (Gemma-4 E2B backbone, Conformer-style head, fine-tuned BigVGAN-v2) resynthesizes it; frozen text LLMs read, edit and clone voices through it (MMAU, SpeechEditBench, Seed-TTS-eval). `zero-shot-tts`, `prosody-control`, `instruction-conditioned-tts`, `transformer-enc-dec-tts`, `gan-vocoder` (five; `spoken-language-model` excluded: LLM frozen, reads text). `high`. Agent ended on an API error after writing its report; page and figure verified (only those files changed, 124 decimals found). Figure 2. |

### 2026-12-28: #206-#215 ingested (batches 46-47)

Corpus 1,698 pages; Q4 249 ingested, 10 accepted. All ten passed (`qc.py` PASS, `numchk.py` 0 unmatched decimals, health check PASS). Main-session hand fixes: LIVoice-Simul lost `flow-matching` from `architecture` (page and index row; the backend is frozen), and the Uzbek VITS org was shortened to match its companion page `2612.07608`. Speech-scene joint LM listener count (14) checked against the PDF. Weekly usage 17% -> 20%; 5-hour 52%.

| # | ID | Main-session notes |
|---|---|---|
| 206 | `2612.24460` Small Enough for One Core | University of Belgrade / Factory Group. 4.6M-parameter eight-language streaming TTS (Conformer-style duration-based encoder, prosody and acoustic stacks, adversarially trained source-filter vocoder) on 123 h of free data; CIs throughout. `architecture: [transformer-enc-dec, GAN]`; six slugs: `transformer-enc-dec-tts`, `gan-vocoder`, `multilingual-tts`, `streaming-tts`, `zero-shot-tts` (60 unseen LibriTTS-R readers), `speaker-adaptation` (10 s to 22 min fine-tuning). No listening test. `moderate`. Figure checked by eye. |
| 207 | `2611.25503` Joint LM for in-the-wild speech-scene generation | Seoul National University (footnote). v2 source; preprint. Own source-aware codec (from OmniCodec; WavLM-distilled semantic tokens per source) plus a Qwen3 LLM generating interleaved speech and environment token streams from a scene description and transcript; fine-tuned on in-the-wild scenes. `task: [TTS]`; six slugs: `autoregressive-codec-tts`, `neural-codec`, `instruction-conditioned-tts`, `disentanglement` (speech/environment streams, DAIEN-TTS precedent), `self-supervised-speech` (WavLM is the distillation target of the generated token space), `subjective-evaluation` (14 listeners). `moderate`. Two figures; the agent checked them. Queued: `disentanglement` and `self-supervised-speech`. |
| 208 | `2612.25816` SOFT | CUHK-Shenzhen / Tencent Hunyuan / Amphion. Accepted by the user 2026-12-27 (ParaBridge precedent). Test-time self-distillation of a full-history teacher into 0.08M to 0.13M fast weights of a short-window student, on frozen speech LMs. The page states no speech is generated or evaluated (text replies; Qwen3-TTS only voices benchmark input; human raters read text while hearing the user clip). `task: [SCA]`; `spoken-language-model` only. `moderate`. Figure (top edge slightly cropped) checked by eye. |
| 209 | `2612.26159` LIVoice-Simul | Tencent (technical report, 25 authors). Open 0.6B and 4B end-to-end simultaneous S2ST (Voxtral Realtime encoder, Qwen3 Thinker with read/write decisions, gated bridge, own AR Qwen3 Talker over FSQ units, frozen Fun-CosyVoice 3 backend), plus FluentS2STBench and the GAP continuity metric. Page `task: [SCA, evaluation]` (metadata stays `[SCA]`). Six slugs: `speech-to-speech`, `spoken-language-model`, `streaming-tts`, `autoregressive-codec-tts` (Talker trained), `multilingual-tts` (Talker trained on zh/en/ja/ko, all evaluated), `evaluation-metrics` (GAP; latency/continuity divergence finding, not human-validated); `zero-shot-tts` cut (cloning by the frozen backend). No listening test. `moderate`, `[engineering-integration, evaluation-contribution]`. LLaMA-Omni 2 linked as `2025.acl-long.912` (cited in its ACL version). Main session removed `flow-matching` from `architecture` (frozen backend; no slug). Queued: three items. |
| 210 | `2612.28729` Duplex-Qwen3-4B | Independent Researcher (page 1 rendered; no logo or acknowledgement). Scope exception (user 2026-12-26). Qwen3-4B LoRA full-duplex turn-taking LM on an 80 ms clock with a factored when/what output head, trained from both sides on released timed synthetic conversations. Page states no speech is generated or evaluated (§7 "this report evaluates neither"; TTS audio deleted after alignment). `task: [SCA]`; `spoken-language-model` only, as the closest slug (input is text, so it misses the slug's rule; turn-taking gate candidate). `moderate`, `[architectural-novelty, dataset-contribution]`. Figure checked by the agent. Queued: closest-slug choice. |
| 211 | `2612.29967` PromptDub | Texas A&M University / Amazon (card **Quamer and Kong**). SLT 2026 pending sentence. VLM + audio LM + LLM write director prompts for a CosyVoice-style TTS whose Qwen2.5-0.5B token generator the authors fine-tune (tokenizer, flow matching and HiFi-GAN frozen); DTW emotion-trajectory metric. `task: [TTS]`; `instruction-conditioned-tts`, `emotion-synthesis`, `autoregressive-codec-tts`, `evaluation-metrics` (methodology finding: EmoSim flat while DTW separates systems; not human-validated), `subjective-evaluation` (MOS N=45, ABX). `moderate`. Table II row labels recovered from the PDF by the agent. Queued: `evaluation-metrics` basis. |
| 212 | `2612.33294` PATHOS-TTS | Tencent / Zhejiang University (email domains only; no institution named anywhere). AAAI 2027 pending sentence. Five-field instruction specification for the speech-token planner (LoRA, depth injector, counterfactual ranking loss) plus native-condition transport of the CAM++ condition and readout adaptation, on CosyVoice3, IndexTTS2 and Qwen3-TTS. `task: [TTS]`; six slugs: `instruction-conditioned-tts`, `emotion-synthesis`, `autoregressive-codec-tts`, `flow-matching` (flow decoder readout adapted), `zero-shot-tts` (held-out ESD speakers), `subjective-evaluation`. `moderate`. Figure checked by the agent. Queued: organization basis, `zero-shot-tts`. |
| 213 | `2612.34401` Low-latency Uzbek VITS for telephony | Tashkent University of Information Technologies / Ministry of Digital Technologies of the Republic of Uzbekistan (main session shortened the university name to match `2612.07608`). VITS from scratch on 25.67 h of one speaker in the 2026 Latin alphabet; normaliser and cached telephony serving; ASR metrics with bootstrap CIs, no listening test. `architecture: [VAE, GAN]`; `gan-vocoder` only (no padding; `streaming-tts` excluded: phrase-level output, no within-utterance streaming). `low`. Links the companion `2612.07608` as cited. Low-resource language candidate (BACKLOG). Queued: `streaming-tts` exclusion. |
| 214 | `2612.35814` LRAC 2.0 baselines | Cisco Systems (Collaboration AI), matching the LRAC 2025 pages. Two 24 kHz transparency baselines adapting VoCodec `2601.13055` (time-frequency encoder/decoder, bounded causal attention, 24-layer RVQ, adversarial training), with resource accounting and RVQ diagnostics; no listening test. `task: [codec]`; `neural-codec`, `gan-vocoder` (two, no padding). `moderate`. Links both LRAC 2025 papers and the metric study `2509.24457`. |
| 215 | `2612.30247` COMUS | The University of Texas at Dallas / Amazon; ICLR 2027 pending-acceptance sentence. End-to-end conversational multi-talker S2ST on an adapted Qwen3-Omni Thinker that predicts per-speaker BiCodec global tokens and speaker-indexed semantic tokens in one stream, plus SODA-SoulX (~26K h EN/ZH, speech data not released). 18-listener test. `speech-to-speech`, `spoken-language-model`, `autoregressive-codec-tts`, `multilingual-tts`, `subjective-evaluation` (five, no padding; `zero-shot-tts` excluded: evaluation speakers not stated as unseen). `moderate` (unreleased speech data). Figure 2. |

### 2026-12-28: #196-#205 ingested (batches 44-45)

Corpus 1,688 pages; Q4 239 ingested, 20 accepted. All ten passed (`qc.py` PASS, `numchk.py` 0 unmatched decimals, health check PASS). Main-session hand fixes: Orpheus-Tajik-TTS gained `fine-tuning` (a valid slug the ingest skill's `related_concepts` list omits, so agents skip it), LISTEN lost a computed oracle gap and its index Org column was spelled out in full ("Institute of Automation, Chinese Academy of Sciences"). AFTER Table II checked against the PDF text. Fish Audio Realtime1-Mini states that its model outputs text and tool calls. Weekly usage 14% -> 17%; 5-hour 26%.

| # | ID | Main-session notes |
|---|---|---|
| 196 | `2612.20156` Irodori-TTS v5 | Independent Researcher (technical report; card `arXiv · 2026 · Preprint`). Japanese flow-matching DiT over a WavLM-aligned audio-VAE latent (Echo-TTS design) with separate Voice and Style captions, tag-aware Duration Predictor, split words/tags guidance, and a four-step MeanFlow student (dots.tts recipe). Automatic metrics only. `task: [TTS]`; `flow-matching`, `zero-shot-tts` (JVS speakers, not in training), `instruction-conditioned-tts`, `prosody-control` (mechanisms only, unevaluated; page says so), `self-supervised-speech`. `multilingual-tts` omitted (English trained, only Japanese evaluated). `moderate`. Earlier-release users (Ruby-OPD) linked as building on v4.1. Figure checked by eye. Queued: `self-supervised-speech` and the two unevaluated control slugs. |
| 197 | `2612.20173` Orpheus-Tajik-TTS | Saidzoda AI Lab. Full fine-tuning of Orpheus-3B (Llama-3 + SNAC) on 5.79 h of one Tajik narrator; 28-run sweep; training-sentence WER 15.91% vs 62.53% on held-out FLEURS; no listening test, no baselines. `task: [TTS]`; `autoregressive-codec-tts`, `speaker-adaptation` (second voice and multi-voice starting points), plus `fine-tuning` added by the main session (the agent called it absent from the skill's slug list; the protocol says it is valid). `multilingual-tts` omitted (Tajik only). `low`. Low-resource language adaptation gate candidate (BACKLOG). Queued: the skill's slug list omits `fine-tuning`. |
| 198 | `2612.20609` LISTEN | Peking University / Tencent / CASIA. AAAI 2027 pending sentence. Listwise speech reward model (Qwen2.5-Omni; SFT on Gemini-3-Pro analyses, heterogeneous-supervision GRPO), test-time position debiasing, then GRPO on Qwen3-TTS. `task: [TTS, evaluation]`; `evaluation-metrics` (validated against own expert ratings), `subjective-evaluation` (10 recruited voice actors and broadcasters), `rlhf-speech`, `autoregressive-codec-tts` (codebook-0 policy trained), `spoken-language-model` (SpeechJudge precedent). `moderate`. Main session removed a computed oracle gap (0.025) and capitalised "Moderate". Figure checked by eye. Queued: `spoken-language-model` on a judge, `moderate` vs `high`. |
| 199 | `2612.20795` Hojo-TTS-Light V2 | HojoAI (technical report; named authors in Contributors, card **Wang et al.**). ~100M continuous-latent AR TTS (pruned Qwen3 LM + per-frame flow-matching DiT head over own AudioVAE latents, CuteTTS recipe) with Stop-Aware GROW RL and guidance-step distillation. Automatic metrics only. `task: [TTS]`; six slugs: `autoregressive-codec-tts` (continuous-latent precedent; BACKLOG candidate), `diffusion-tts`, `zero-shot-tts`, `multilingual-tts` (zh+en trained and evaluated), `streaming-tts` (latency/RTF measured), `rlhf-speech`. `moderate`. No figure (overview only). Pocket TTS linked through its cited CALM paper `iclr-2026-MFrJ3NzA5H` (verified 2026b reference). Continuous-latent AR gate candidate (BACKLOG). |
| 200 | `2612.14337` Cross-lingual voice-preservation evaluation in S2ST | Alibaba / SJTU / Shanghai Innovation Institute. Adapted WavLM source-reference speaker-similarity evaluator (bilingual identity adaptation, then ranking distillation from a target-reference teacher) plus PairAcc, on EMIME. `task: [SCA, evaluation]`, empty `architecture` (no generator). `speech-to-speech`, `evaluation-metrics`, `subjective-evaluation` (177 single-judgment human pairwise comparisons, filtered by ECAPA agreement; listeners unspecified). `self-supervised-speech` omitted (WavLM only in the metric). `moderate`. S3-S2ST not cited, not linked. Queued: `subjective-evaluation` basis. |
| 201 | `2612.21367` EchoSeal | Yunnan University / JD Explore Academy. AAAI 2027 pending sentence. Message-conditioned watermark adapters (gated cross-attention residuals) inside frozen HiFi-GAN, BigVGAN and DiffWave vocoders, with a trained detector. No listening test. `task: [TTS]` (watermarking precedent); `architecture: [GAN, diffusion]`; `gan-vocoder`, `diffusion-tts` (two, no padding; contribution sits inside the frozen vocoders). `moderate`. None of the corpus watermarking pages is cited. Figure checked by eye. Queued: vocoder slugs under the frozen-backbone rule. |
| 202 | `2612.21664` Fish Audio Realtime1-Mini | Fish Audio (technical report; card **Fish Audio Team**). Accepted in triage. Speech-in, text-out 35B-A3B Thinker with a causalized frozen audio encoder; mid-training, SFT and three RL stages (last on simulated noisy calls). Page states the model outputs text and tool calls; the agent's speech comes from Fish Audio TTS and turn-taking from Fish Audio ATD, neither part of the contribution. `task: [SCA]`; `spoken-language-model`, `speech-to-speech` (full agent scored on the AA S2S leaderboard; page separates agent-level from Thinker-only scores), `rlhf-speech` (RL on a speech-in model fits "RL on a speech model"). `subjective-evaluation` omitted (third-party Arena preference). `moderate`. Queued: `speech-to-speech`, `subjective-evaluation` omission, level. |
| 203 | `2612.21839` AFTER | Shanghai Jiao Tong University (journal-template footnote). Training-free GMM-HMM modelling of attention heads in frozen AR TTS (ACI 2 soft masks) plus a light alignment calibrator for word boundaries; four AR families (Qwen3-TTS, CosyVoice3, VoxCPM2, dots.tts). `task: [TTS]`; `autoregressive-codec-tts`, `streaming-tts` (streaming text input, first-audio latency, online boundary tracking evaluated); `zero-shot-tts` omitted (cloning not part of the method). `moderate`. Links LACI `2609.16989`; earlier ACI (SLT 2024) has no page. Table II checked against the PDF by the main session. Figure checked by the agent. |
| 204 | `2612.21896` BED | Tsinghua University / Ant Group (same-group convention). Average-velocity training (boundary-condition target reconstruction plus dynamic temporal-scale expansion curriculum) for three-step flow-matching TTS, on F5-TTS and the authors' own DiTAR-style AR model; beats SplitMeanFlow (no page). `task: [TTS]`; `flow-matching`, `autoregressive-codec-tts` (DiTAR-style model trained and reported), `zero-shot-tts`, `multilingual-tts` (own EN+ZH Emilia models, both evaluated), `subjective-evaluation` (10 raters, N-MOS/S-MOS). `moderate`, `architectural-novelty` (new objective). Figure checked by eye. |
| 205 | `2612.23558` Bridge-Duplex | Korea University / Murf AI. Under review (preprint). Persistent semantic/generative dual-stream full-duplex S2S dialogue with selective bridge attention and dialogue next-latent prediction, on F-Actor `2026.findings-acl.242` (retrained) and Moshi `2410.00037` (LoRA). LLM judges only (no listening test). `task: [SCA]`; `spoken-language-model`, `speech-to-speech` (two, no padding; the acoustic stream is retrained only with the backbones' own objectives, so no `autoregressive-codec-tts`). `moderate`. Figure checked by eye. |

### 2026-12-27: #186-#195 ingested (batches 42-43)

Corpus 1,678 pages; Q4 229 ingested, 30 accepted. All ten passed (`qc.py` PASS, `numchk.py` 0 unmatched decimals, health check PASS). Main-session hand fixes: AmphionLive card corrected to `arXiv · 2026 · Preprint` (my pre-flight note had asked for a "Technical Report" card, which no page uses), and I, ERICA lost `subjective-evaluation` (the user study varies only the visual embodiment). RoCS-Turn and Heard Enough to Act state that they generate no speech. Weekly usage 9% -> 13%; 5-hour 82%.

| # | ID | Main-session notes |
|---|---|---|
| 186 | `2612.12745` CP-DSR | PolyU / Shenzhen SolidMind / Nanjing University / Shenzhen Loop Area Institute. Dysarthric speech reconstruction through a CTC-compressed continuous SSL prefix into four pre-trained token TTS backbones (LoRA or full fine-tuning of the AR generator, then GRPO). `task: [VC]` (patient's own speech, SS metric). `voice-conversion`, `autoregressive-codec-tts` (trained AR generator; frozen flow-matching/vocoder parts earn nothing), `rlhf-speech`, `self-supervised-speech`, `subjective-evaluation`. Links Re-Sonance (cited). Figure checked by eye. Queued: `self-supervised-speech` on a CTC-fine-tuned WavLM frontend. |
| 187 | `2612.13684` AmphionLive | Amphion Technology / CUHK-Shenzhen. Open full-duplex voice agent (Qwen LoRA over a streaming Nemotron encoder, yield decision head, async backend agent) plus EmiliaDuplex (55.8k generated hours, released). `task: [SCA]`; `spoken-language-model`, `speech-to-speech` (two, no padding; the fine-tuned Dots TTS talker is frozen and unevaluated, so no TTS tag or `streaming-tts`). `high`. Main session corrected the card to `arXiv · 2026 · Preprint` (my note had asked for "Technical Report"). Figure checked by eye. Queued: `high` level. |
| 188 | `2612.14317` Writability of generation targets | Adventists AI / Zhejiang University / University of Virginia / University of Sydney (affiliation footnote read from the rendered page 1). Same 350M AR talker trained on ten targets; writability gap. `task: [TTS, SCA]` (deployed full-duplex thinker-talker). Six slugs: `autoregressive-codec-tts`, `flow-matching` (talker's flow head), `neural-codec`, `spoken-language-model`, `evaluation-metrics` (writability protocol; UTMOS ranks the codec opposite to listeners), `subjective-evaluation`; `speech-to-speech` cut at the cap. Queued: `evaluation-metrics` basis and the cap trade. |
| 189 | `2612.14602` Health-communication TTS evaluation | HelpMum Africa. Adapted OuteTTS (LoRA) and Qwen3-TTS (fine-tuning), one model per language, for Hausa, Yoruba, Igbo and Nigerian Pidgin; blinded pair judgments plus content-stratified stress test. `task: [TTS, evaluation]`; `autoregressive-codec-tts` (authors train the AR codec models), `subjective-evaluation` (two, no padding). `multilingual-tts` omitted (per-language adaptation, 2026-10-22 rule). Card surname Okenla (names printed surname-first). Queued: card surname. |
| 190 | `2610.34653` Heard Enough to Act | NTU / AI Singapore. Submitted to ICASSP 2027 (preprint, no sentence). Early tool calling with earliest-actionable-point supervision; LoRA on frozen Qwen3-Omni; synthetic 786-hour corpus (corpus release not stated; only pipeline and scripts promised). `task: [SCA]`; `spoken-language-model` only (outputs tool calls, not speech, stated on the page; Chatterbox-turbo builds the corpus and earns nothing). |
| 191 | `2612.16022` LongCat-AudioDiT2 | Meituan (card **Xin et al.** from the contributor list). Unified post-training (diffusionNFT RL plus DMD/DMDR few-step distillation, Self-Forcing for AR) for the NAR LongCat-AudioDiT and a new block-wise AR flow-matching variant with an `<EOP>` stop frame. `architecture: [flow-matching, VAE, autoregressive-LM]`. Six slugs: `flow-matching`, `diffusion-tts`, `autoregressive-codec-tts` (DiTAR precedent), `zero-shot-tts`, `multilingual-tts` (own models trained on Chinese and English, evaluated in both), `rlhf-speech`. No human raters (`[!warning]`). Two figures checked by eye. |
| 192 | `2612.41148` I, ERICA | Meta (29 authors). Accepted in triage; speech side tagged only (avatar rendering summarized briefly). Full-duplex cascade (Whisper, Llama-3.1-8B, own streaming TTS: 1B AR backbone over Mimi codes plus a diffusion head, rejection-sampling self-training). `task: [SCA, TTS]`; `streaming-tts`, `autoregressive-codec-tts`, `diffusion-tts`, `speech-to-speech`. No `spoken-language-model` (cascade). Main session removed `subjective-evaluation`: the 20-rater VR study varies only the visual embodiment, the speech is identical across conditions; TTS is scored automatically. MELLE duplicate pair already in BACKLOG. |
| 193 | `2610.25292` Expert supervision in TTS preference optimization | NUS (same authors as MSpoofTTS `2603.05373`, linked as cited). Direct vs Bridge routes for four preference objectives with real and synthetic experts on CosyVoice and GPT-SoVITS students. `rlhf-speech`, `autoregressive-codec-tts` (students' AR generators trained); two slugs, no padding. No human raters. Qwen-block row labels of Table 3 confirmed against the PDF by the main session. Queued: `zero-shot-tts` omitted. |
| 194 | `2612.18324` WaveRL | Zhejiang University / Alibaba Group. GRPO with a waveform-bridged teacher-likelihood reward from frozen TTS teachers (Qwen3-TTS, CosyVoice 3) into Fun-Audio-Chat and Step-Audio 2 mini. `task: [SCA]`; `spoken-language-model`, `speech-to-speech`, `rlhf-speech`, `emotion-synthesis` (EmoAlign, RAVDESS emotion instructions), `subjective-evaluation` (human preference on 50 VStyle samples; rater count not reported). Links VoxMind (cited). Significance wording follows Table 15 intervals. Figure checked by eye. Queued: `TTS` task omitted. |
| 195 | `2612.10891` RoCS-Turn | SJTU / Ant Group. Streaming turn-taking predictor (LoRA Qwen3-1.7B over frozen MOSS-Audio-Tokenizer features, staggered streaming ASR, resumption head); Phoenix-VAD precedent. The page states it generates no speech (Method and Limitations). `task: [SCA]`; `spoken-language-model` only. Real-user data not released (no `dataset-contribution`). Phoenix-VAD not cited, so not linked. Figure checked by eye. |

### 2026-12-27: #176-#185 ingested (batches 40-41)

Corpus 1,668 pages; Q4 219 ingested, 40 accepted. All ten passed (`qc.py` PASS, `numchk.py` 0 unmatched decimals, health check PASS). Main-session hand fixes: Spero-1 (one comparison reworded), and `2612.12071` (a checkpoint-SIM overstatement corrected, `self-supervised-speech` removed). Four NeurIPS 2026 camera-ready cards (GS-Codec, EchoChat, VIPBench, WaveGen); Facto carries the preprint card with the NeurIPS note. Weekly usage 3% -> 9%.

| # | ID | Main-session notes |
|---|---|---|
| 176 | `2612.07804` VoXtream3 | KTH. Full-stream 80-language zero-shot TTS on Mimi with a hybrid AR plus mixture-of-Gaussians head. `autoregressive-codec-tts`, `streaming-tts`, `zero-shot-tts` (prompt speakers removed from training, Appendix B), `multilingual-tts`. Links VoXtream and VoXtream2. Copied baseline numbers and the Urdu script caveat stated on the page. Figure checked by eye. Queued: significance level. |
| 177 | `2612.08475` Spero-1 | PatientDesk AI. Qwen3-TTS-12Hz-1.7B LoRA voice locking for two fixed voices, DPO and Dr. GRPO with rule-based rewards, Triton serving. `autoregressive-codec-tts`, `speaker-adaptation`, `rlhf-speech`, `streaming-tts`, `evaluation-metrics` (pre-registered MOS-panel validation against human Elo). Leaderboard rank attributed and dated, with a `[!warning]` (pre-RL clips). Main session reworded one anchor comparison so the order of values is unambiguous. Queued: `subjective-evaluation` omitted. |
| 178 | `2612.11830` SkyAudio-V1 | Skywork AI (SkyAudio Team; card from the metadata first author). Unified speech, music and sound model: tokenizer plus Transfusion-MoT backbone; speech side only tagged. `architecture: [flow-matching, hybrid]`; `flow-matching`, `zero-shot-tts`, `multilingual-tts`, `instruction-conditioned-tts`. No `neural-codec` (speech reconstruction not evaluated); no listening test. Appendix tables cited by PDF captions. Two figures checked by eye. |
| 179 | `2610.04651` GS-Codec | Ben-Gurion University of the Negev. NeurIPS 2026 card (camera-ready footer). Gaussian-splatting bottleneck in place of VQ/FSQ, GAN-trained decoder: `neural-codec`, `gan-vocoder`, `subjective-evaluation` (blinded MUSHRA and MOS; listener count not reported). Speech-only evaluation. Table 1 rebuilt from the PDF text. TaDiCodec and DualCodec left unlinked (duplicate records; DualCodec pair already in BACKLOG). Figure checked by eye. |
| 180 | `2610.04826` EchoChat | CUHK / Microsoft. NeurIPS 2026 card. Accepted in triage. Kimi-Audio-based empathetic SpeechLLM with a silent reasoning trace and spoken response; reward includes an audio-alignment score. Six slugs: `spoken-language-model`, `speech-to-speech`, `rlhf-speech`, `emotion-synthesis`, `subjective-evaluation` (three annotators rate the generated speech), `evaluation-metrics` (EchoEval, judge agreement with humans). Text-content vs speech results kept separate; EchoChat is third on the audio score. Figure checked by eye. Queued: significance level. |
| 181 | `2611.05638` VIPBench | Northwestern University. NeurIPS 2026 card (Track on Evaluations and Datasets). Human voice-identity benchmark (124,876 judgments, 1,290 listeners) with Sonic 3 and CosyVoice 2 clones; no model trained. `evaluation-metrics`, `subjective-evaluation` (two slugs). No `zero-shot-tts` (clones from existing systems). Dataset release as stated. Queued: significance level. |
| 182 | `2611.12527` WaveGen | Ajou University / KT Corp. NeurIPS 2026 card. End-to-end flow-matching text-to-waveform with Spectral Forcing (no codec, mel or vocoder). `flow-matching`, `zero-shot-tts`, `multilingual-tts` (English and Chinese), `subjective-evaluation` (20 MTurk raters). `high`. Seven tables rebuilt from the PDF; the page says the 680M headline model differs from the ablated recipe and that MOS intervals overlap. Figure checked by eye. Queued: `high` level. |
| 183 | `2611.18898` Facto | Ubisoft La Forge / Concordia / Mila / Stellenbosch. Pre-acceptance arXiv version: preprint card plus the NeurIPS italic note (as `2610.20181`). `task: [codec, VC, TTS]` (dedicated zero-shot VC evaluation; own AR TTS on the tokens). Six slugs at the cap: `neural-codec`, `self-supervised-speech` (WavLM features), `disentanglement` (SVD factorization vs PCA, probes), `voice-conversion`, `autoregressive-codec-tts`, `gan-vocoder`; `zero-shot-tts` and `subjective-evaluation` cut at the cap. Figure checked by eye. Queued: significance level and SCA omission. |
| 184 | `2612.10275` R2Sing | Southeast University / Nanjing Normal University / Purple Mountain Laboratories. AAAI 2027 pending sentence. Training-free steering of frozen ACE-Step 1.5 for speech-referenced singing cloning; new CDTS-Prob timbre metric. `singing`, `diffusion-tts`, `zero-shot-tts` (unseen VCTK/AISHELL-3 speakers; output is singing), `evaluation-metrics`. All metrics automatic. Figure checked by eye. Queued: `diffusion-tts` on a frozen backbone and the `evaluation-metrics` basis. |
| 185 | `2612.12071` Codec latents as flow-matching targets | IIT Madras (SPRING Lab; same group as RTD). Replaces A-DMA mel targets with frozen AudioDec continuous latents; vocoder reconstruction study of mel/AudioDec/EnCodec/DAC. `flow-matching`, `zero-shot-tts`, `neural-codec`, `subjective-evaluation`. Hand fixes: SIM "lower at every checkpoint" corrected to 200k-400k (higher at 100k, 0.5413 vs 0.533), and `self-supervised-speech` removed (HuBERT only via the inherited alignment loss). Queued: `neural-codec` basis. |

### 2026-12-27: #166-#175 ingested (batches 38-39)

Corpus 1,658 pages; Q4 209 ingested, 50 accepted. All ten passed (`qc.py` PASS, `numchk.py` 0 unmatched decimals, health check PASS). One main-session hand fix: EmoPilot lost `autoregressive-codec-tts` (frozen backbone rule). Weekly usage reset; 0% -> 3%.

| # | ID | Main-session notes |
|---|---|---|
| 166 | `2610.36777` S3-S2ST | SJTU / SII / Alibaba. `task: [SCA]`; `speech-to-speech`, `spoken-language-model` (adapted Qwen3.5-4B Thinker reads source speech), `autoregressive-codec-tts` (trained Talker), `subjective-evaluation`. Flow-matching renderer frozen (no slug). Internal 9-pair test set marked not public. Architecture figure checked by eye. |
| 167 | `2612.00824` UTMOST | Tokyo / KAIST / AIST. `task: [TTS, evaluation]`; `evaluation-metrics`, `emotion-synthesis`, `self-supervised-speech` (fine-tuned WavLM features; UTMOS and UTMOSv2 pages carry the slug). Challenge rank attributed to the T02 ensemble only. Queued: SSL fine-tuned-encoder edge. |
| 168 | `2612.01343` BA | Queen's University. `task: [TTS, evaluation]`; `zero-shot-tts`, `evaluation-metrics` (metric selection overturned by dialect classifiers and 18 native listeners), `subjective-evaluation`. BA is an inference-time wrapper around unchanged VoxCPM2 weights (no training; `architecture: []`). Queued: `zero-shot-tts` (FLEURS speakers not stated unseen). |
| 169 | `2612.01849` Dr.EMO | Northeastern University / Kunming University of Science and Technology. GRPO on CosyVoice 2 and 3 with a de-biased SER reward. `rlhf-speech`, `emotion-synthesis`, `autoregressive-codec-tts`, `evaluation-metrics` (reward models validated against human labels; metric-ranking finding), `subjective-evaluation`. Table numbers follow the PDF (Figure 2 heatmap shifted the parse labels). Page authors from `authors_full` (11). Queued: field-significance type. |
| 170 | `2612.05282` RTD | IIT Madras. LoRA few-call student distilled from frozen 32-call OmniVoice `2604.00688`. `architecture: [diffusion]` (masked generative precedent); `related_concepts: [diffusion-tts, zero-shot-tts]` (two, no padding; `distillation` is a training term, not a slug). Figure 1 checked by eye. |
| 171 | `2612.05410` Caesura | Manifestro (single author). Text-free conversational pretraining (about 96k hours, Mimi tokens), then prefix reading. `autoregressive-codec-tts`, `prosody-control` (two slugs). No `self-supervised-speech` (self-trained), no `zero-shot-tts` (cloning disclaimed). Queued: field-significance type and `prosody-control` scope. |
| 172 | `2612.05670` Heard but Not Spoken | NTU / Meta Superintelligence Lab. Step-Audio 2 mini with Warning-Elicited DPO on spoken rollouts. `spoken-language-model`, `speech-to-speech`, `rlhf-speech`, `emotion-synthesis` (emotional delivery of the output speech is scored, by an LLM judge). Content vs delivery gains kept separate; CI overlap respected. |
| 173 | `2612.05671` EmoPilot | Zurich / Idiap / Stenograf / CNRS / Toulon. SLT 2026 pending sentence. Label-free emotion cue predictors steering frozen IndexTTS2. Main session dropped `autoregressive-codec-tts` and its bullet (frozen backbone reused unchanged; `interspeech-2026-0919` rule), leaving `emotion-synthesis`, `zero-shot-tts`, `subjective-evaluation`. Table VIII from the PDF; figure checked by eye. Queued: `zero-shot-tts`. |
| 174 | `2612.06192` MSMTP | CUHK / Tencent Hunyuan / Huawei. AAAI 2027 pending sentence. `task: [SCA, TTS]` kept (TTS on CosyVoice 2/3 and Step-Audio 2 mini; spoken QA on VocalNet and LoRA-adapted GLM-4-Voice). `autoregressive-codec-tts`, `spoken-language-model`, `speech-to-speech`, `zero-shot-tts`, `subjective-evaluation` (unblinded, first in Limitations). Table 4 row labels recovered from the PDF; figure checked by eye. |
| 175 | `2612.07608` Uzbek TTS data requirements | Tashkent University of Information Technologies. F5-TTS fine-tuning vs VITS from scratch: `architecture: [flow-matching, VAE, GAN]`; `flow-matching`, `gan-vocoder`, `evaluation-metrics` (silence-trimming pitfall; UTMOS vs listener gap), `subjective-evaluation` (19 native listeners). No `multilingual-tts` (single-language rule). MMS-TTS limited to "highest WER" (its CER is not the highest). |

### 2026-12-26: #165 pre-flighted and ingested (single paper)

Corpus 1,648 pages; Q4 199 ingested, 60 accepted. Passed (`qc.py` PASS, `numchk.py` 0 unmatched decimals); no hand fixes. Pre-flight: no venue claim, no arXiv twin, Adobe author overlap with EmpDPO, VoiceDesigner and SpeechOp (none cited; the offline teacher is in-house and unnamed).

| # | ID | Main-session notes |
|---|---|---|
| 165 | `2611.38447` CaDiS | Adobe Research / University of Rochester. `task: [TTS, VC]` (dedicated VC instance with target-speaker SIM/SMOS and rhythm/expression preservation). `architecture: [diffusion, flow-matching]` (called a diffusion transformer, trained with a flow-matching objective). `self-supervised-speech` on ContentVec content features. Table 4 VC block rebuilt from the PDF. Queued: slug trade at the six-slug cap. |

### 2026-12-26: #159-#164 ingested (batch 37)

Corpus 1,647 pages; Q4 198 ingested, 61 accepted; the pre-flighted queue (batches 32-37) is used up. All six passed (`qc.py` PASS, `numchk.py` 0 unmatched decimals); no main-session hand fixes. Weekly 88% -> 90%.

| # | ID | Main-session notes |
|---|---|---|
| 159 | `2611.36104` Prominence and boundary strength modulation | Voxygen / Univ. Rennes, IRISA / Univ. South Brittany, IRISA / CNRS. SLT 2026 pending sentence. Cites and links the authors' `2026.lrec-1.437` (source of the BIPP predictor). Figure checked by eye (the paper's Fig. 2, adapted FastSpeech2). Two slugs only (`transformer-enc-dec-tts`, `prosody-control`; BigVGAN not trained, UTMOSv2 only). Queued: low vs moderate significance. |
| 160 | `2611.36516` Consonant evaluation study (fricatives) | Mahindra University / Karya / HHU Düsseldorf / University of Florida. Same group as `2611.35127`, not cited (their earlier SSW 2025 study has no page). Analysis-only: `architecture: []`, `evaluation-metrics` only. |
| 161 | `2611.30927` SpeechSplice | Matsuo Institute / University of Tokyo. Findings of EACL 2027 pending sentence (source: arXiv comment; the PDF names no venue). Training-free, so `training: []` and no architecture-derived slugs. Pronunciation control has no slug (BACKLOG front-end item updated). |
| 162 | `2611.36921` WaveRVQ | LY Corporation / CMU. SLT 2026 pending sentence. `task: [codec, TTS]` (trains a 319M SpeechLM TTS on its tokens); 15-listener ACR test. Page states two places where the tables are narrower than the paper's text (EnCodec clean WER 3.7 vs 2.8 in Table II, checked in the PDF). |
| 163 | `2611.37197` Japanese spoken-written vocabulary gap | University of Tokyo / Sakana AI. Ruby-OPD `2611.06403` cited and linked; `2609.30773` cited for preprocessing. Qwen3-TTS talker fine-tuned, frozen sub-talker earns no `hybrid`. Two slugs only; the front-end vocabulary gap is recorded in BACKLOG. |
| 164 | `2611.29455` PAWP-TTS | Independent Researcher (acknowledgement: "independent research by the author"; thanks WiseYak for compute and data). FastSpeech 2 family with an adversarially trained Vocos-style decoder. `multilingual-tts` on English, Nepali and code-mixed output. Queued: organization and `evaluation-metrics` basis. |

### 2026-12-26: #154-#158 ingested (batch 36)

Corpus 1,641 pages; Q4 192 ingested, 67 accepted. All five passed (`qc.py` PASS, `numchk.py` 0 unmatched decimals); no main-session hand fixes. Weekly 87% -> 88%.

| # | ID | Main-session notes |
|---|---|---|
| 154 | `2611.33937` InstructTTS-OPD | ZJU / SII / SJTU / XMU / Tencent Hunyuan. GROW `2608.03215` and ReStyle-TTS `2601.03632` cited and linked; Route-DMD not cited. `subjective-evaluation` on a blind human A/B test (rater count not reported). Queued: `evaluation-metrics` basis. |
| 155 | `2611.34241` TigerTTS | Wiz Holdings (single author). FastSpeech-style drafter trained, so `transformer-enc-dec-tts`; `self-supervised-speech` on FSQ tokens over pretrained HuBERT features. NMOS rater type not stated, so no `subjective-evaluation`. Moshi cited as 2406.15731, linked to the corpus page `2410.00037` by title. |
| 156 | `2611.35127` Spectral boundary failures in voiceless obstruents | Independent Researcher / HHU Düsseldorf / University of Florida. Analysis-only study: `architecture: []`, a single concept (`evaluation-metrics`; no perceptual test, per §4). Analyzed systems linked. |
| 157 | `2611.36091` TAPD | CASIA / UCAS. `task: [SCA]`; the student's speech input rests on Figure 2 ("Query Speech"). `subjective-evaluation` omitted (humans only spot-checked the Gemini judge). Queued: `instruction-conditioned-tts` on a speech LLM following speaking-style instructions. |
| 158 | `2611.36094` Codec training with implicit bandwidth extension | Spotify. `task: [TTS, codec]` (trains its own VALL-E-like TTS on each codec). U-Codec cited under a different title, linked to `2510.16718` (author list matches). MUSHRA with 30 listeners. |

### 2026-12-26: #149-#153 ingested (batch 35)

Corpus 1,636 pages; Q4 187 ingested, 72 accepted. All five passed (`qc.py` PASS, `numchk.py` 0 unmatched decimals after one fix). Weekly 85% -> 87%.

| # | ID | Main-session notes |
|---|---|---|
| 149 | `2611.29226` Tenlai-TTS 2.0 | Tencent Yuanbao / Tencent Ethereal Audio Lab. Earlier Tenlai-TTS `2606.09234` cited and linked as the discrete-token predecessor. Queued: `autoregressive-codec-tts` on a continuous-latent LLM TTS. |
| 150 | `2610.01012` Watch Your Speech (BMVC 2026) | Soongsil University / Seoul National University. BMVC card from the proceedings parse. Main session corrected 103.874 to 103.8737 (the value printed in the PDF; the parse had rounded it). |
| 151 | `2611.29557` S2SCORE | IIT Dharwad / IIT Jammu. SLT 2026 pending sentence only, so preprint. `evaluation-metrics` earned (correlated with human judgments); `subjective-evaluation` on the paper's own listening study. |
| 152 | `2611.30723` BiSAT | JAIST. Trains its own flow-matching decoder, so the slug stays. Queued: `self-supervised-speech` rests on SSL initialization of the tokenizer encoder. |
| 153 | `2611.13614` Emilia2 | CUHK-Shenzhen / UIUC (17 authors). Dataset plus test set, validated with two models the authors train (Emilia2-AR, Emilia2-NAR). Emilia `2407.05361` linked as the predecessor (DNSMOS thresholds reused); NV-Bench `2603.15352` linked (its NVASR model produces the NV tags); VoxSafeBench not cited. `multilingual-tts` earned (both models trained on 41 languages, evaluated on 24). `subjective-evaluation` qualifies but was dropped at the six-slug cap. Queued: field significance and the masked-generative vocabulary gap. |

### 2026-12-26: #144-#148 ingested (batch 34)

Corpus 1,631 pages; Q4 182 ingested, 77 accepted. All five passed (`qc.py` PASS, `numchk.py` 0 unmatched decimals). Weekly 84% -> 85%.

| # | ID | Main-session notes |
|---|---|---|
| 144 | `2611.24993` The landscape of AI speech generation and deepfake detection (survey) | University of Edinburgh (single author; independent-opinion statement noted once). Survey template. Main session dropped `subjective-evaluation` (a survey runs no listening test; the MOS-versus-MUSHRA critique moved into the `evaluation-metrics` bullet) and reworded "central current acoustic-model paradigm" (adoption language). |
| 145 | `2611.25569` UMelCodec (IEEE SPL) | USTC (page-1 footnote). Preprint card with the peer-reviewed link and italic note. Main session recorded the SPL version in metadata; journal_date 2026-11-17 from the Crossref record-creation date, published_date 2026-11-19 -> 2026-11-17 (still Q4; `review | re-dated` logged). |
| 146 | `2611.27214` EAF-TTS | Country Garden Services Group / Tongji University. Main session dropped `transformer-enc-dec-tts` (frozen FastSpeech-style duration front end reused unchanged; frozen-backbone rule); `architecture` keeps the term. |
| 147 | `2611.27601` PromptTTSD | BUPT / BIGAI. AAAI template line only, so preprint. Main session dropped `flow-matching` (SoulX-Podcast flow stage frozen and reused; Poly-InstructTTS precedent). VoTSpeech `2610.14694` linked as training on PromptDialog. |
| 148 | `2611.28290` Preserving prosody in speaker anonymization | University of Washington. Uses the prosody encoder of the same authors' `2606.00407` (cited, linked). Fine-tunes both the CosyVoice 2 LLM and flow model, so both slugs stay. |

### 2026-12-26: #139-#143 ingested (batch 33)

Corpus 1,626 pages; Q4 177 ingested, 82 accepted. All five passed (`qc.py` PASS, `numchk.py` 0 unmatched decimals). Weekly 82% -> 84%.

| # | ID | Main-session notes |
|---|---|---|
| 139 | `2611.20254` VoxMel | Six institutions (SII, XMU, SJTU, Fudan, ZJU, Kyoto). The agent skipped the parse's figure-1 (a lab logo) and embedded the printed Figure 1 (checked by eye). `multilingual-tts` on one Emilia-trained model evaluated in English and Chinese. |
| 140 | `2611.22593` BiVoC (binarized vocoder, IEEE TASLP) | IoA CAS / UCAS / Tencent (page-1 footnote). Preprint card, peer-reviewed link and italic note as `2610.20181`. Main session recorded the TASLP version in metadata and re-dated by the Crossref record-creation date (journal_date 2026-11-10; published_date 2026-11-17 -> 2026-11-10, still Q4; `review | re-dated` logged), as for AKDQ and `2610.20181`. |
| 141 | `2610.36911` Basque speech LM (IberSPEECH 2026) | UPV/EHU. Proceedings parse, IberSPEECH card. The paper links LLaMA-Omni2 as `2505.02625`, which exposed a duplicate page pair: `2505.02625` and `2025.acl-long.912` are both ingested and both in claim YAMLs. New BACKLOG item, needs a user decision. |
| 142 | `2611.24094` 21Codec | Leiden University. `task: [codec]` on the page (no TTS system trained; metadata `task` stays as fetched). `streaming-tts` follows the streaming-codec precedent (`2509.13670`, `2603.05887`). Queued: `disentanglement` basis. |
| 143 | `2611.24125` Location Matters | Leiden University (same authors as 21Codec, not cited). `disentanglement` excluded (fixed per-layer gates are a conditioning layout, not a training mechanism). Queued. |

### 2026-12-26: #134-#138 ingested (batch 32)

Corpus 1,621 pages; Q4 172 ingested, 87 accepted; both Q3 late additions of this slice ingested. All five passed (`qc.py` PASS, `numchk.py` 0 unmatched decimals). Weekly limit raised to 95% for this session (user); weekly 80% -> 82% over the batch.

| # | ID | Main-session notes |
|---|---|---|
| 134 | `2609.26255` SceneTTS-Bench | Q3 late addition. BUPT / DeepLogic / University of California. Main session reworded two Wiki Connections bullets (CosyVoice 3 "competitive... without a pronounced weakness" replaced by its ranks; IndexTTS2 "lowest UAR" now notes it is not distinguishable from CosyVoice 3, p = 0.12). Queued: `emotion-synthesis`. |
| 135 | `2612.28076` Text Judges Can't Hear | Q3 late addition; NLPCC pending sentence. Independent Researcher (no affiliation, logo or acknowledgement). Queued: `subjective-evaluation` omitted. |
| 136 | `2610.12474` TTS-Q | Wyze and four universities. One overview figure. Queued: the metadata abstract describes a different method from the v3 PDF (page follows the PDF). |
| 137 | `2612.31279` G2P frontends and TTS for six languages of Nepal | Ampixa. Main session dropped `evaluation-metrics` (contrast probes never validated against human judgment). Queued: `multilingual-tts` on the language-coverage exception. |
| 138 | `2611.19832` ProTTS | IIIT Hyderabad. One architecture figure. The page records that the paper's "surpasses all supervised methods" holds on German only (Italian 0.861 vs 0.87 in Table 1; checked in the PDF). |

### 2026-12-25: verification queue resolved (22 rows, #104-#133)

Decided with the user in seven groups of similar calls. Page edits (all passing the ingest health check): AuEmoChat `2607.15755` gains `spoken-language-model` (now consistent with FacialTalker, Chain-Talker and UniTalker); ESDCodec `2611.14043` drops `gan-vocoder` (inherited DAC adversarial loss); ZONOS3-Mini `2611.16525` gains `GAN` in `architecture`. Metadata: Ruiqi Li added to `2026.findings-aacl.78` (RSE-TTS's list was already complete in `authors_full`). Rule clarified in docs/ingest-protocol.md: the standard cloning test sets count as unseen-speaker evidence for `zero-shot-tts`. BACKLOG additions for the quarter gate: conversational TTS and voice agents, a language-expansion framing for `multilingual-tts`, a `streaming-tts` scope note, speech-LM safety and audio-LLM-as-judge under "Other gaps", and an M5-TTS v2 re-check. All other rows accepted as written.

### 2026-12-25: #129-#133 ingested (batch 31)

Corpus 1,616 pages; Q4 169 ingested, 69 accepted. All five passed (`qc.py` PASS, `numchk.py` 0 unmatched decimals). This empties the batches 26-31 pre-flight queue.

| # | ID | Main-session notes |
|---|---|---|
| 129 | `2611.15464` RSE-TTS | VoxNexus. Main session linked MOSS-TTS-Local-Transformer to `2603.18090`. Queued: `zero-shot-tts` basis; the metadata author list leaves out the 11th author. |
| 130 | `2611.16525` ZONOS3-Mini | Zyphra. Main session set `task: [TTS, codec]` (ZAC-1 codec trained and evaluated). Queued. |
| 131 | `2611.19030` Speaker diversity in instruction-guided TTS | NTU / NVIDIA. New BACKLOG candidate: TTS bias and fairness audits. Queued. |
| 132 | `2611.19145` Cross-token transfer for non-verbal TTS | Meta. Main session dropped `flow-matching` (frozen decoder). New BACKLOG candidate: non-verbal vocalization. Queued. |
| 133 | `2611.19787` Rethinking post-training | Alibaba Group / Nanjing University. Queued: `architectural-novelty` versus `engineering-integration`. |

### 2026-12-25: #124-#128 ingested (batch 30)

Corpus 1,611 pages; Q4 164 ingested, 74 accepted. All five passed (`qc.py` PASS, `numchk.py` 0 unmatched decimals apart from arXiv IDs in links).

| # | ID | Main-session notes |
|---|---|---|
| 124 | `2611.10035` Ninada | Organization "Independent Researcher" (no affiliation on page 1). Queued. |
| 125 | `2611.13811` Antalia-2 Mini | Organization PatientDesk AI. Added to the low-resource-language BACKLOG candidate. |
| 126 | `2611.13875` DialInstruct-TTS | NAIST. `flow-matching` kept (trained ControlNet branch on a frozen flow DiT). `speech-editing` BACKLOG candidate. Queued. |
| 127 | `2611.14043` ESDCodec | WeChat / Tencent Inc. `disentanglement` omitted (no ablation). Queued: `gan-vocoder` scope for a codec decoder. |
| 128 | `2611.14774` An LLM Is All You Need | AveraLabs. Full-duplex floor control added to the `turn-taking` BACKLOG candidates. Queued. |

### 2026-12-25: #119-#123 ingested (batch 29)

Corpus 1,606 pages; Q4 159 ingested, 79 accepted. All five passed (`qc.py` PASS, `numchk.py` 0 unmatched decimals).

| # | ID | Main-session notes |
|---|---|---|
| 119 | `2607.24430` FacialTalker (Let Me Look at You) | ACM MM card. Six slugs, including `spoken-language-model` (the opposite call to AuEmoChat). Both pages are queued together. |
| 120 | `2607.26541` Prosody-driven jailbreaks | ACM MM card; accepted in triage. One slug (`spoken-language-model`). Queued: the speech-LM safety gap. |
| 121 | `2611.12406` REAL | Clean. `task: [evaluation]`: TTS was dropped because the reward model never trains TTS (SpeechJudge `2510.14664` precedent). |
| 122 | `2611.12501` Text grouping in simultaneous speech translation | Accepted in triage. Queued: `streaming-tts` scope (the slug has no written scope note). |
| 123 | `2026.trustaudio-1.5` Arabic fake-audio perception | Clean; low, `subjective-evaluation` only (38 native listeners). The agent did not use Table 10, whose z and p values look internally inconsistent. |

### 2026-12-25: #114-#118 ingested (batch 28)

Corpus 1,601 pages; Q4 154 ingested, 84 accepted. All five passed (`qc.py` PASS, `numchk.py` 0 unmatched decimals apart from arXiv IDs in links).

| # | ID | Main-session notes |
|---|---|---|
| 114 | `2611.09057` Short-response selection | Clean; only `self-supervised-speech` (frozen HuBERT, as for the other turn-taking pages). Outputs are never evaluated as speech. Queued; ID added to the `turn-taking` candidate. |
| 115 | `2611.10162` M5-TTS | Clean, six slugs. Queued: the arXiv abstract's "10-listener evaluation" is absent from v1 (the only version), so the page follows the PDF (VoiceJudge only). |
| 116 | `2611.11179` Guidance at pure noise (FSU) | Clean. Queued: moderate/high boundary; few-step guidance has no slug. |
| 117 | `2026.multilll-1.6` Indian cross-lingual TTS benchmark | Clean. Card `MultiLLL 2026 · 2026 · Workshop` plus `[→ Preprint]`. Table 3 Malayalam rows restored from the PDF. The corpus reached 1,600 pages. |
| 118 | `2607.15755` AuEmoChat | First ACM MM camera-ready card (venue ACM MM, url to the DOI, preprint link). Queued: `spoken-language-model` omitted, although the same group's Chain-Talker and UniTalker carry it. |

### 2026-12-25: #109-#113 ingested (batch 27)

Corpus 1,596 pages; Q4 149 ingested, 89 accepted. All five passed (`qc.py` PASS, `numchk.py` 0 unmatched decimals apart from arXiv IDs in links).

| # | ID | Main-session notes |
|---|---|---|
| 109 | `2612.02468` Swarlekha | The main session removed `flow-matching` from `architecture` (frozen S3Gen; TransDubber precedent). Queued as a vocabulary gap; new BACKLOG candidate "Low-resource language adaptation". |
| 110 | `2611.08011` Route-DMD | Clean. The teacher AuK is linked. Editing (MMAE) and processing tasks are reported in prose only. ID added to the `speech-editing` candidate. |
| 111 | `2026.findings-aacl.121` BAEmpEval | Clean (the `inconsistent` QC hit is the paper's own interface note). Queued: `subjective-evaluation` is borderline (raters build gold labels); only two slugs. |
| 112 | `2026.findings-aacl.78` Audio editing survey | Clean; `conceptual-contribution`. The page's author list follows the PDF (16 authors). Queued; ID added to the `speech-editing` candidate. |
| 113 | `2611.08251` VoxCanvas-41M | Clean; `dataset-contribution`. Queued: `instruction-conditioned-tts` stands in for speech editing, and the level is at the moderate/high boundary. ID added to the `speech-editing` candidate. |

### 2026-12-24/25: #104-#108 ingested (batch 26)

Corpus 1,591 pages; Q4 144 ingested, 94 accepted. All checks passed for all five (`qc.py` PASS, `numchk.py` 0 unmatched decimals).

| # | ID | Main-session notes |
|---|---|---|
| 104 | `2611.04282` TTSonic | Clean. `VC` kept (own VC mode, Seed VC benchmark, three dedicated VC baselines). Table 9 row labels rebuilt from the PDF. Queued: `neural-codec` dropped at the six-slug cap. |
| 105 | `2611.04511` Detector-guided vocoder training | Clean. WIFS 2026 pending-acceptance sentence. MUSHRA (20 expert listeners) is shown only as a plot, so its value is "not reported". |
| 106 | `2611.06010` Holistic parallel supervision for expressive S2ST | Clean. `[dataset-contribution, engineering-integration]` (VC-DUB data recipe). The +1.29 MOS gain is the paper's own figure (verified). TRACE-EVC is not cited, so it is not linked. |
| 107 | `2611.06403` Ruby-OPD | Clean; one slug (`flow-matching`). Queued as a vocabulary gap (pronunciation control); the ID is added to the BACKLOG "Text Front-End Concept" candidate. |
| 108 | `2611.06982` Speculative listening (full-duplex SLMs) | Clean. Affiliations verified on page 1. Agent wall time was about 12.8 hours (the token count was normal). |

### 2026-12-24: #99-#103 ingested (batch 25; pre-flighted queue complete)

Corpus 1,586 pages; Q4 139 ingested, 99 accepted. All 40 pre-flighted papers (#64-#103) are ingested.

| # | ID | Main-session notes |
|---|---|---|
| 99 | `2610.40505` Interpretable acoustic features (SAE) | Clean. `[autoregressive-codec-tts, prosody-control]`, matching the CosyVoice3 SAE precedent `2606.10029`. Frozen models, so `architecture: []`. |
| 100 | `2611.00690` TransDubber (timeline-preserving S2ST) | Clean. Six slugs, including `rlhf-speech`; the CosyVoice 3 flow decoder is frozen, so no `flow-matching`. |
| 101 | `2611.03718` NepTTS-Bench / NepaliMOS | Clean (UTMOS precedent for `self-supervised-speech`, wav2vec 2.0 backbone). The code-release contradiction (abstract vs §I) is verified in the PDF. |
| 102 | `2607.23811` Apple decoupled temporal-depth "DiT" | Clean. A cross-entropy RVQ-token generator with DiT-style conditioning (verified), so `autoregressive-LM`. Queued (codec task). |
| 103 | `2611.02602` Prosody in ASR encoders (EoT) | Clean, `[negative-result]`. Queued (`self-supervised-speech` comes only from the replication). |

### 2026-12-24: #94-#98 ingested (batch 24)

Corpus 1,581 pages; Q4 134 ingested, 104 accepted. Batch 24 complete.

| # | ID | Main-session notes |
|---|---|---|
| 94 | `2610.38384` Irish pronunciation-supervised TTS | Clean. `[autoregressive-codec-tts, rlhf-speech, evaluation-metrics]` (Qwen3-TTS fully fine-tuned; reward-ranked fine-tuning). |
| 95 | `2026.mint-1.6` MINT VAP turn-taking | Clean. `[self-supervised-speech]` only (frozen CPC). Queued (inconsistent turn-taking precedent tags). |
| 96 | `2610.39427` EmpDPO | Clean. `[rlhf-speech, prosody-control, flow-matching, multilingual-tts, subjective-evaluation]`. |
| 97 | `2610.39885` AKDQ | IEEE SPL preprint page with the italic note. Clean. Queued (Early Access date). |
| 98 | `2610.40372` Audio-prompt selection | Clean; frozen TTS systems, so `architecture: []`. Queued (type call). |

### 2026-12-24: #88-#93 ingested (batches 22-23; pre-flighted queue complete)

Corpus 1,576 pages; Q4 129 ingested, 109 accepted. All 30 pre-flighted papers (#64-#93) are ingested.

| # | ID | Main-session notes |
|---|---|---|
| 88 | `2026.salma-1.1` TurnStyle | Generates style-prompt text only, with no speech synthesized. The page is written; corpus fit is queued for a user decision. The main session removed `autoregressive-LM` (frozen Llama). |
| 89 | `2026.salma-1.9` Am I Audible Now? | Clean. `[neural-codec]` only. The main session reset frontmatter `venue` from "SALMA 2026" to "workshop" (majority precedent; card keeps SALMA 2026). |
| 90 | `2026.winlp-main.7` AmhTTS | The main session removed `GAN` (HiFi-GAN not trained) and added `fine-tuning`. The page notes the §6.3 prose vs Table 7 mismatch (41.9/4.9 vs 41.8/6.1), which the main session verified in the PDF. |
| 91 | `2608.02673` dots.tts.edit | Clean. dots.tts and HoliTok are cited and linked. Queued (no `speech-editing` slug; the metadata author list is missing 1 of 10). |
| 92 | `2610.29123` Mandarin character-level prosody | Clean. The F0-gap observation was verified against §3.1 and Table 3. Queued (`neural-codec` for the tokenizer analysis). |
| 93 | `2610.38316` DRC-TTS | The main session fixed the card (`arXiv · 2026 · Preprint`). Frozen Mimi, so no `neural-codec`. `2604.12438` not cited. |

### 2026-12-24: #83-#87 ingested (batch 21 end, batch 22)

Corpus 1,570 pages; Q4 123 ingested, 115 accepted. Batch 21 (#79-#83) complete.

| # | ID | Main-session notes |
|---|---|---|
| 83 | `2610.34688` STIA | Page `task: [TTS]`; metadata `[TTS, VC]` left as filtered (an impersonation attack, not a conversion system). SpInv linked. Queued. |
| 84 | `2610.34807` ImageTTS | Clean. Flow-matching objective, so no `diffusion-tts`. SpeechEdit not cited. Queued (type call). |
| 85 | `2610.35008` Persona-line conflict CoT TTS | The main session added the evaluated backbone IndexTTS 2.5 (`2601.03888`) to `related_papers` (not in the reference list). `2608.31035` not cited. |
| 86 | `2610.36126` ConformalMOS | Clean (UTMOS precedent for `self-supervised-speech`). The page notes a calibration-error cell and a width trend that contradict the paper's own Eq. 8 and prose. The main session verified both on the rendered Figure 2 (wav2vec α = 0.2: coverage 0.920, error printed 0.020). |
| 87 | `2610.37912` Segmental accent evaluation | Clean. `task: [evaluation]` (metadata `[evaluation, TTS, VC]`). AccentBox and Pairwise Evaluation cited and linked; the other two same-author papers not cited. |

### 2026-12-24: #79-#82 ingested (batch 21 start)

Corpus 1,565 pages; Q4 118 ingested, 120 accepted. Batch 20 (#74-#78) complete.

| # | ID | Main-session notes |
|---|---|---|
| 79 | `2026.findings-emnlp.296` S2M-Inject | Agent's tags kept: `multilingual-tts` out, `instruction-conditioned-tts` in. Queued. |
| 80 | `2026.findings-emnlp.997` LoSATok | Agent's `flow-matching` kept (authors train the DiT). The main session added it to `architecture`. Queued. |
| 81 | `2609.33742` DuraS2ST | Clean (EMNLP 2026 version). |
| 82 | `2610.34408` LeanTTS | Clean. `[flow-matching, zero-shot-tts, multilingual-tts, gan-vocoder]`. Preset-voice tokens not tagged `speaker-adaptation`. Queued. |

### 2026-12-24: #76-#78 ingested (batch 20 end)

Corpus 1,561 pages; Q4 114 ingested, 124 accepted.

| # | ID | Main-session notes |
|---|---|---|
| 76 | `2026.findings-emnlp.2182` EVA-Bench | The main session removed `speech-to-speech` (benchmark of existing agents) and added `subjective-evaluation` (linguists label agent audio, STEB rule). The pre-flight author note was wrong (the Anthology PDF has all 13 authors). Queued. |
| 77 | `2026.findings-emnlp.2270` StreamAlign | Clean. `[neural-codec, spoken-language-model, subjective-evaluation]` (AMT raters on continuations). |
| 78 | `2026.findings-emnlp.254` SEAM | The main session removed `diffusion-tts` (frozen VibeVoice head, contribution in the input embeddings). Queued. |

### 2026-12-24: #72-#75 ingested (batch 19 end, batch 20 start)

Corpus 1,558 pages; Q4 111 ingested, 127 accepted. Batches 18-19 (#64-#73) complete.

| # | ID | Main-session notes |
|---|---|---|
| 72 | `2026.findings-emnlp.1120` Multi-neighbor token prediction | The main session added `subjective-evaluation` (MOS/SMOS labelled "Subjective evaluation"; rater pool not described). Queued. |
| 73 | `2026.findings-emnlp.1201` RelayS2S | Clean. KAME (2510.02327) is not in the corpus; `2609.30773` is a follow-up on KAME, not KAME itself, so it is correctly unlinked. |
| 74 | `2026.findings-emnlp.1437` MP-Bench | The main session removed `subjective-evaluation` (annotators rated transcripts). The cause was the main-session prompt note ("audio or responses"); later prompts say "never transcripts or text". Queued. |
| 75 | `2026.findings-emnlp.2130` Listening to the Slides | Clean. Step-Audio 2 LoRA-adapted for speech inpainting; `autoregressive-codec-tts` and `spoken-language-model`. |

### 2026-12-24: #68-#71 ingested (Q4 batch 18 end, batch 19 start)

The user asked to keep going until close to the session limit, so no go-ahead pause between groups of four. Corpus 1,554 pages; Q4 107 ingested, 131 accepted.

| # | ID | Main-session notes |
|---|---|---|
| 68 | `2026.emnlp-main.381` Unlocking the Spoken Style | No speech synthesized (text front-end narrow accept). The agent left `related_concepts` empty; the main session added `fine-tuning` with a bullet (empty-list rule). Queued (significance). |
| 69 | `2026.emnlp-main.406` BiMTokenizer | The main session added `autoregressive-LM` to `architecture` to match `autoregressive-codec-tts` (the paper's own downstream AR TTS). The agent run took 69 minutes. The DualCodec double page is already a BACKLOG item. Queued. |
| 70 | `2026.emnlp-main.737` FlexLTS | The main session removed `self-supervised-speech` (AV-HuBERT on the visual stream only, HoliDubber rule). TTS fallback for lip-to-speech, queued. |
| 71 | `2026.emnlp-main.995` FSM full-duplex decoupled data | Clean; `related_concepts: [speech-to-speech]` only (cascade; the LLM reads ASR text). |

### 2026-12-24: #64-#67 ingested (Q4 batch 18, first 4 papers)

Pre-flighted 20 more papers first (batches 20-23, #74-#93), so 30 are ready. Then #64-#67 were ingested one at a time (Mitigation B; cleanup, QC and numchk after each; content and infra commits pushed per paper). No scope stops. Corpus 1,550 pages; Q4 103 ingested, 135 accepted.

| # | ID | Main-session notes |
|---|---|---|
| 64 | `2026.emnlp-main.2618` DuplexGen | Same-name paper `2608.16053` noted on the page and linked only as a distinct work (the batch 18-19 pre-flight note had missed it). `task: [SCA]`: it fine-tunes the full-duplex PersonaPlex. The two paper discrepancies on the page (4B SOC cell; Table 9 0.352 vs Table 6 0.335) were verified against the PDF. |
| 65 | `2026.emnlp-main.267` EmbodiChat | The main session removed `autoregressive-codec-tts` (frozen GPT-SoVITS reused unchanged, `interspeech-2026-0919` rule) with its bullet. Page `task: [TTS]` (metadata `[TTS, SCA]`). Speech is never evaluated. Queued. |
| 66 | `2026.emnlp-main.2700` MENASpeechBank | The main session removed `zero-shot-tts` (unseen status of the XTTS-v2 references not established, `2606.05367` rule) with its bullet. Page `task: [TTS, SCA]`. Queued. |
| 67 | `2026.emnlp-main.378` Emotion-control circuit | Kept the agent's types; queued. The PDF author "Ye Gao" is "Ashley Gao" in the Anthology metadata; the metadata name was kept (DuplexGen "Tony Woo" precedent; the card uses surnames only). |

### 2026-12-24: verification queue resolved (8 items)

All 8 items queued on 2026-12-23 were decided one at a time with the user (see Manual Verification Queue). Six kept as written. Two page edits, both passing QC and the ingest health check:

| ID | Change |
|---|---|
| `2610.29150` Where Does Timbre Hide | `self-supervised-speech` restored with a Wiki Connections bullet: the concept's layer-specialization and speaker-leakage claims cover probing studies, so "no generator consumes the features" is not the test. `subjective-evaluation` stays removed (listeners rated filtered natural speech). |
| `2026.emnlp-main.202` TTS-Hub | `instruction-conditioned-tts` added (sixth slug) and a `[[2402.01912\|Parler-TTS]]` bullet added; the architecture tags match Parler-TTS's own page. |

Precedents confirmed: an off-the-shelf generator used only as a data source gets no architecture tag (`2607.08409`), while an off-the-shelf model whose output conditions the method keeps its concept slug (`2610.29351`, VC-built anchor); plain difference-of-means steering is not `architectural-novelty`, a trained steering transform is (`2610.27403` vs. SteerSpeech `2610.10415`).

### 2026-12-23: #34-#63 ingested (30 papers); pre-flighted 30 done

All 30 pre-flighted papers of batches 12-17 were ingested one at a time (Mitigation B; cleanup, QC and numchk after each; content and infra commits pushed per paper). No scope stops. Q4 now 99 ingested, 139 accepted; corpus 1,546 pages.

| # | ID | Main-session notes |
|---|---|---|
| 39 | `2610.25942` Speech LLMs That Breathe | Main session added `autoregressive-codec-tts` and `flow-matching` (architecture tags without their slugs) plus two Wiki Connections bullets. |
| 40 | `2610.26168` VISAGENT | Main session added `autoregressive-codec-tts` (same omission). From #41 every prompt carries the explicit architecture-to-slug mapping line; no further omissions. |
| 45 | `2610.29150` Where Does Timbre Hide | Main session removed `self-supervised-speech` and `subjective-evaluation` against the standing rules, with their bullets. Queued. |
| 50 | `2608.09930` Beyond Naturalness | Switched to EMNLP `2026.emnlp-main.1857` at pre-flight; page from the peer-reviewed PDF. |
| 56-63 | EMNLP 2026 records | Industry Track cards read `EMNLP 2026 (Industry) · 2026 · Conference` (Findings pattern; the ACL 2025 precedent used the plain card, so the user may prefer that). Four records carry `[→ Preprint]` arXiv twins. |
| 61 | `2026.emnlp-main.2331` | Moshi linked (cited base model); MoshiRAG not cited, not linked. |
| 62 | `2026.emnlp-main.2349` | Full-Duplex-Bench pages linked (cited in related work). |

Agent-flagged and main-session judgments queued: 8 items (2610.27403, 2607.08409, 2609.29768, 2610.29150, 2610.29345, 2610.29351, 2610.32042, 2026.emnlp-main.202). Several agent runs took 7 to 48 minutes, likely approval waits; the tool and path of those prompts are still unidentified. Usage about 3.8% of the 5-hour window and 0.5% weekly per paper (untracked log in `../usage-tracking/`).

### 2026-12-21: reserves R1-R2 and #31-#33 ingested (5 papers)

| # | ID | Significance; concepts | Main-session notes |
|---|---|---|---|
| R1 | `2610.20172` MultiPartyTurnBench | moderate (`evaluation-contribution`, `empirical-benchmark`); spoken-language-model, evaluation-metrics | Main session added `evaluation-metrics` (the `evaluation` task tag needs it; TurnBench and Full-Duplex-Bench precedent). |
| R2 | `2610.20955` codec probing | moderate (`empirical-benchmark`, `evaluation-contribution`); neural-codec, evaluation-metrics | Analysis, no model; results mostly plots, numbers from the text and Table 4 only. |
| 31 | `2610.21143` CoSTA | moderate (`architectural-novelty`); four concepts | Main session corrected "the external references score higher" to name Qwen2.5-Omni only (Kimi-Audio and GLM-4-Voice score below CoSTA). Flag queued. 55-minute run (likely an approval wait). |
| 32 | `2610.21452` ELLSA 2 | moderate (`architectural-novelty`, `evaluation-contribution`); spoken-language-model, speech-to-speech, autoregressive-codec-tts | Main session added `autoregressive-codec-tts` (synthesizer fine-tuned in joint training; SALMONN-omni precedent). Speech-side tags only. Flag queued. |
| 33 | `2607.18317` TTSYoruba | low (`engineering-integration`); subjective-evaluation | Preprint card (under review). Single concept, no architecture term. |

Usage across the day: about 5.2% of the 5-hour window and 0.7% weekly per paper (untracked log in `../usage-tracking/`).

### 2026-12-21: #20-#30 ingested (11 papers); pre-flighted 30 done

| # | ID | Significance; concepts | Main-session notes |
|---|---|---|---|
| 20 | `2610.16036` Prime-EVC | moderate (`architectural-novelty`); five concepts | Clean. |
| 21 | `2610.16276` preference post-training study | moderate (`empirical-benchmark`); four concepts | Two "inconsistent" QC hits quote the paper's own wording. Flag queued. |
| 22 | `2610.17461` TGSLM | moderate (`architectural-novelty`); spoken-language-model, autoregressive-codec-tts, flow-matching | Main session added `autoregressive-codec-tts` and its bullet (the backbone predicts Mimi semantic tokens autoregressively; the architecture tag needs its slug). |
| 23 | `2607.04140` DELTA-TTS | moderate (`architectural-novelty`); five concepts | Non-archival ICML workshop sentence; no NeurIPS mention. EditVoice's `related_papers` entry now resolves. |
| 24 | `2609.08703` TontaubeV1 | moderate (`architectural-novelty`); four concepts | Independent Researcher (no affiliation, logos or acknowledgements). |
| 25 | `2610.17716` MCRL-VC | moderate (`architectural-novelty`); four concepts | SLT pending sentence. AR Transformer seq2seq VC kept as `transformer-enc-dec` (Tacotron and Tacotron 2 precedent). `2606.01905` not cited, not linked. |
| 26 | `2610.17838` on-policy speaker personalization | moderate (`architectural-novelty`); four concepts | Clean. |
| 27 | `2610.18247` PACT | moderate (`architectural-novelty`, `engineering-integration`); six concepts | The CosyVoice 3 / ref [22] citation mismatch on the page verified against the PDF. Same-author papers not cited, not linked. |
| 28 | `2610.19499` Revise-TTS | low (`engineering-integration`); five concepts | Flag queued. |
| 29 | `2610.19553` long-form full-stream TTS | moderate (`architectural-novelty`); four concepts | Flag queued. |
| 30 | `2610.19774` LP-TTS-Bench | moderate (`evaluation-contribution`, `architectural-novelty`); six concepts | Main session reworded "OPD drives most of the gain" to "Effect of OPD" (the paper does not attribute most of the gain). Flag queued. |

### 2026-12-21: #10-#19 ingested (10 papers)

One paper at a time with usage logged after each (untracked `../usage-tracking/`). Usage per paper about
5% of the 5-hour window, 0.7% weekly. Content-ingest writes allowed in the local Claude settings; some
agents still ran 48-165 minutes, so a permission prompt is likely still stopping them.

| # | ID | Significance; concepts | Main-session notes |
|---|---|---|---|
| 10 | `2610.12993` E3-System | moderate (`architectural-novelty`, `dataset-contribution`); six concepts incl. disentanglement | Flag queued (disentanglement via VC-built pseudo targets). |
| 11 | `2609.11523` emotion/duration post-training | moderate (`architectural-novelty`, `empirical-benchmark`); six concepts | Clean. |
| 12 | `2610.14479` AphaVoice | low (`engineering-integration`); five concepts | SLT 2026 pending sentence; Matcha-TTS tagging precedent; `[!warning]` (no human or clinical evaluation). |
| 13 | `2610.14694` VoTSpeech | moderate (`architectural-novelty`); four concepts | Two baselines linked through the papers they are cited from, described as such. |
| 14 | `2610.14776` Audio8-TTS | moderate (`architectural-novelty`, `engineering-integration`); five concepts | Human Elo reported without numbers; `subjective-evaluation` kept (real blind listening tests), limitation stated. |
| 15 | `2610.15082` GAMW | moderate (`architectural-novelty`); flow-matching, autoregressive-codec-tts | Backbone-only slugs, as the two earlier watermarking pages. |
| 16 | `2610.15353` KOMOS | moderate (`evaluation-contribution`); evaluation-metrics, subjective-evaluation | Clean. |
| 17 | `2607.23027` Singlish TTS | moderate (`empirical-benchmark`); five concepts | No multilingual (metadata `task` keeps the fetched value). |
| 18 | `2608.07462` SemBridge | moderate (`architectural-novelty`); six concepts | Page `task: [TTS, singing]` (singing evaluated); metadata keeps `[TTS, codec]`. |
| 19 | `2609.29889` EditVoice | moderate (`architectural-novelty`); flow-matching, zero-shot-tts, subjective-evaluation | Main session added accepted `2607.04140` (DELTA-TTS, cited) to `related_papers`. Flag queued. |

### 2026-12-20/21: batches 6-7 and #8-#9 ingested (9 papers)

One paper at a time against the 5-hour usage window (user: stop at 90%; the window reset at 00:00 during
#9, which closed the run). Usage per paper about 5% of the 5-hour window and 0.6% of the weekly limit
(range +3 to +8%); agent runtimes 3 to 27 minutes, except AdaptDuplex at 2 h 14 min.

| # | ID | Significance; concepts | Main-session notes |
|---|---|---|---|
| 1 | `2610.20181` NIL-TTS (TASLP) | moderate (`architectural-novelty`); flow-matching, rlhf-speech, zero-shot-tts, multilingual-tts, subjective-evaluation | Preprint card with the TASLP link and italic note. Clean. Also fixed the batch-1 first-name card on `2610.06057` (Ozkose). |
| 2 | `2610.09448` DeMaR | moderate (`architectural-novelty`); diffusion-tts, zero-shot-tts | 0.29/0.14/0.04 pp deltas are the paper's own numbers. Flag queued. |
| 3 | `2610.09831` gender-bias calibration | moderate (`architectural-novelty`); instruction-conditioned-tts, autoregressive-codec-tts | Binding Effect `2603.20743` cited and linked. Clean. |
| 4 | `2610.10415` SteerSpeech | moderate (`architectural-novelty`); emotion-synthesis, autoregressive-codec-tts, subjective-evaluation | Table 1 rebuilt from the PDF by the agent. Clean. |
| 5 | `2608.16235` NormToken | moderate (`architectural-novelty`); neural-codec, self-supervised-speech, voice-conversion, zero-shot-tts, flow-matching, autoregressive-codec-tts | Main session: `transformer-enc-dec` -> `autoregressive-LM` and `transformer-enc-dec-tts` -> `autoregressive-codec-tts` (the BART T2U decodes autoregressively; `transformer-enc-dec` is the non-autoregressive family). VC flag queued. |
| 6 | `2610.11437` EDICT | moderate (`architectural-novelty`, `evaluation-contribution`); six concepts | Clean. |
| 7 | `2610.11461` SRSP | moderate (`architectural-novelty`); instruction-conditioned-tts, rlhf-speech, autoregressive-codec-tts, evaluation-metrics | Main session dropped `flow-matching` from `architecture` (inherited CosyVoice3 decoder, no matching concept), index row synced. LLM judge only: `[!warning]`, no subjective-evaluation. |
| 8 | `2607.29125` M3-DuplexBench | moderate (`evaluation-contribution`, `empirical-benchmark`); spoken-language-model, speech-to-speech, evaluation-metrics | Agent read one other paper page for field formatting (rule slip, no content copied). SALM-Duplex duplicate pair it noticed is already in BACKLOG. |
| 9 | `2609.29217` AdaptDuplex | moderate (`architectural-novelty`); spoken-language-model, speech-to-speech, autoregressive-codec-tts, streaming-tts, rlhf-speech | Dated 2026-12-21 (ran across midnight). Clean. |

### 2026-12-20: batch 5 ingested (5 papers); pre-flighted 25 done

- `2610.07727` HiPLEX (Qualcomm / KAIST): moderate, architectural-novelty; two figures; Table 2-4
  numbering and Appendices C-Q read from the PDF. `generation.date` unquoted (fixed by hand; the
  quote reminder is now in every prompt).
- `2610.08276` training-free voice anonymization (DKU / Xiaomi / CUHK-Shenzhen): moderate,
  architectural-novelty (inference-time guidance); `task: [VC]` on frozen Seed-VC v2.
- `2610.08887` emotion directions in Moshi (independent researcher): moderate, negative-result +
  conceptual-contribution; RTCA pending-acceptance sentence; scope check passed (steered output
  audio is scored). The agent's report of a duplicate `2308.10248` index row was false (one row).
- `2610.09211` BanglaBox (independent researchers): moderate, dataset-contribution +
  engineering-integration; one `[!warning]` on the indirect BnTTS comparison.
- `2610.14056` Hearing's Blind Spots (Deployment Inc.): low, empirical-benchmark + negative-result;
  no compute saving demonstrated, stated first in Limitations. Main session dropped
  `subjective-evaluation` (single author-listener ABX pilot), consistent with Paradee `2610.06817`.
- Health: ingest PASS (0 errors, 1,158 baseline warnings, 1,481 pages). Weekly limit 10% -> 13%.
- Rules promoted to `docs/ingest-standing-block.md`, protocol section 4 and the ingest SKILL.md: surname-only card authors, no parsing-pipeline mentions, quoted `generation.date`, sharper `self-supervised-speech` test. `2609.18677` metadata author corrected (Graves -> Grave, user-verified).
- Wrap-up: merged to main (infra 5bd6baa, content dda6064); site bumped to content dda6064 (site 497ccab), Pages deploy succeeded.
- Verification queue walked through with the user: eight items resolved (two page changes of significance or tags, two `self-supervised-speech` removals, `2607.10162` rejected). `self-supervised-speech` test made explicit: the SSL model must supply representations the generator works with (input, target or token space); a self-trained auxiliary encoder, or a speaker-verification or ASR model used as a loss, does not count.

### 2026-12-20: batch 4 (4 of 5 ingested, 1 stopped on scope)

- `2610.07524` region-aware masking for cross-lingual TTS (Netflix): moderate, architectural-novelty;
  `multilingual-tts` left out (all evaluated output is English). Main session removed a "labelled
  Table 2 in the parsed text" line (the PDF prints Table 3); the parse-leak rule is now in every prompt.
- `2607.10162` sound symbolism in speech LMs: **not written; the agent stopped on scope.** A bouba/kiki
  perception study of eight speech LMs on human pseudoword recordings with text answers; no
  generation, conversion or synthetic-speech evaluation (metadata relevance 0.55). Matches the
  curiosity-paper reject precedent. Still `accepted`; awaiting the user's decision.
- `2609.18677` Voice of Reason (Kyutai / Gradium, COLM 2026 proceedings version): moderate,
  architectural-novelty (flagged); `task: [SCA]`; Table 1 rebuilt from the PDF. Metadata author
  "Edouard Graves" vs "Grave" in the PDF; the page uses the PDF spelling, metadata left as fetched.
- `2609.27599` EmphTTS (Aalto): moderate, architectural-novelty; Table 1 significance markers taken
  from the PDF (the parse put them on the wrong rows).
- `2610.07647` Loud and Clear (KIT / CMU): moderate, architectural-novelty (new inference-time
  steering rule); `streaming-tts` from its streaming-mode evaluation.
- Health: ingest PASS (0 errors, 1,158 baseline warnings, 1,476 pages). Weekly limit 6% -> 10%.

### 2026-12-20: batch 3 ingested (5 papers)

- `2610.04757` prompt-consistency inference for zero-shot flow-matching TTS (Microsoft): moderate,
  architectural-novelty (a new inference procedure, per the SKILL.md definition); training-free, two
  concepts only (`flow-matching`, `zero-shot-tts`).
- `2610.05215` NeuMark-Native watermarking (Nagoya): moderate, architectural-novelty;
  `self-supervised-speech` kept (WavLM and wav2vec 2.0 losses with ablation evidence; flagged).
  THRIVE `2610.04235` not cited, so not linked.
- `2610.05575` prosodic style from text (Bournemouth): moderate, negative-result +
  evaluation-contribution; described as analysis under the design-input precedent, no architecture tags.
- `2607.03666` TRACE-EVC (JHU): moderate, architectural-novelty + dataset-contribution; six concepts,
  `self-supervised-speech` left out at the cap (flagged).
- `2610.06817` Paradee (independent researcher): moderate, engineering-integration (flagged: the
  training-free phase-locking post-filter could count as a new inference procedure).
- Surname-only card note added to each prompt: no first-name slips this batch. `numchk.py` clean on
  all five.
- Health: ingest PASS (0 errors, 1,158 baseline warnings, 1,472 pages). Weekly limit 4% -> 6%.

### 2026-12-20: batch 2 ingested (5 papers)

- `2610.01961` multi-sample synthetic supervision for accent conversion (EURECOM): moderate,
  architectural-novelty (flagged, see queue); `task: [VC]`, overview figure embedded.
- `2610.03058` GOLF-inv, label-free F0 and phase tracking by inverse singing synthesis (QMUL): moderate,
  architectural-novelty. In scope only through its copy-synthesis evaluation (Table 1, singing only,
  no listening test); page `task: [singing]` (metadata `TTS` left as fetched), no architecture tags,
  only `singing` (flagged, see queue).
- `2610.03390` DriftTTS (UMass Amherst / WPI): moderate, architectural-novelty; same-name sentence for
  `2610.22960` in Novelty Assessment. Main session reworded "the dominant quality lever" and added
  the by-item MOS p-value (p = .044) next to the by-subject one (p = .31).
- `2610.04235` THRIVE watermarking for autoregressive TTS (ECNU / Huaqiao): moderate,
  architectural-novelty; only `autoregressive-codec-tts` (no watermarking concept; never pad).
- `2610.04488` LLM agents automating RL for TTS (NTU / Shanda / NII / Tsinghua): moderate,
  engineering-integration + conceptual-contribution; `flow-matching` kept (GRPO trains the FM decoder).
- Recurring agent slip: card authors written with first names ("Weizhi Liu et al.") on 3 of 5
  pages; fixed by hand to surnames. No unquoted dates this batch. `numchk.py` clean on all five.
- Health: ingest PASS (0 errors, 1,158 baseline warnings, 1,467 pages).
- Weekly limit 0% -> 4% over the five papers (after the reset).

### 2026-12-19: batch 1 ingested (5 papers)

- `2507.02115` PPG2Speech (SSW 2025, ISCA version; late addition, Q3 2025): moderate,
  engineering-integration + evaluation-contribution. Paper inconsistency verified: §4.3.1 prose gives
  unseen SECS 0.86, Table 3 gives 0.81 (0.86 is the seen value); page uses the table.
- `2611.32795` Mimi prosody probing (Speech Prosody 2026, ISCA version; late addition, Q2 2026): low,
  empirical-benchmark; only `neural-codec` (analysis, nothing else qualifies).
- `2610.00063` CPU TTS serving report (late addition, Q3 2026): low, engineering-integration; no
  architecture or concept tags (serving layer; never pad).
- `2610.06057` Turkish TTS objective evaluation (SPECOM 2026, preprint plus link and note; late
  addition, Q3 2026): low, empirical-benchmark; CosyVoice is CosyVoice 3 (reference [6]); possible
  PESQ/STOI label swap in Table 1 left as printed (unverifiable).
- `2610.01952` StateVC (training-free VC): moderate, architectural-novelty; `architecture: [GAN]` for the
  frozen kNN-VC HiFi-GAN, no `gan-vocoder` (not trained here), overview figure embedded.
- Recurring agent slip: the `generation.date` left unquoted on 2 of 5 pages (fixed by hand; qc.py
  catches it). `numchk.py` now skips DOI prefixes.
- Weekly limit 88% -> 91% over the five papers (about 0.6% per paper).
- Wrap-up: merged to main (infra 26bfe7c, content 8cbe82b); site bumped to content 8cbe82b (site 7e6419c), Pages deploy succeeded.

### 2026-12-17: Q4 fetch, EMNLP 2026 and IJCNLP-AACL 2026

- Fetch window locked to 2026-12-15 (user); the rest of December comes at the quarter close.
- `scripts/fetch/acl.py`: date-table entries `("EMNLP", 2026)` 2026-10-24 and `("IJCNLP-AACL", 2026)`
  2026-11-06; IJCNLP-AACL and EACL Findings no longer mapped to ACL; new `--events` (one event's
  volumes plus its co-located Findings and workshops, nothing else from the year) and `--include-ids`
  (hand-triaged keyword misses written anyway; the filter agent still scores them).
- 105 papers matched (66 keyword, 39 triaged): 69 new pending records, 6 duplicates rejected after the
  author screen, 36 title matches to existing records. 14 frozen pages gained the EMNLP or IJCNLP-AACL
  link and note, dates unchanged. TokenMapper `2609.12563` venue corrected to `IJCNLP-AACL`.
- Health: ingest PASS (0 errors, 1,158 baseline warnings); metadata PASS (0 errors, 71 baseline
  warnings, none on records touched today).

---

## Manual Verification Queue

Papers where the ingest agent emitted `review_flags` in its INGEST_RESULT signal. Review these
after the session batch is complete: check the paper page and resolve each flag by hand.

| Paper ID | Flag | Agent note |
|----------|------|------------|
| `2611.32795` | field_significance | `empirical-benchmark` vs `negative-result`: the paper challenges Mimi's semantic/acoustic codebook split on small-scale, partly informal evidence. Main session kept `empirical-benchmark` (a probe of an existing codec, not a failed method). **Resolved 2026-12-19: user confirmed `empirical-benchmark`.** |
| `2610.06057` | source table labels | Table 1's SQUIM "PESQ" column holds about 0.99 and "STOI" about 3.7 to 3.9; STOI is bounded 0-1, so the labels appear swapped in the paper. The page reports the labels as printed. **Resolved 2026-12-19 (user):** Key Results now says "the row labelled" for both, and a Limitations line notes the apparent swap with the range evidence; values kept under the paper's labels. |
| `2610.01961` | field_significance | `architectural-novelty` (new supervision construction and categorical accent embeddings on an unchanged Vevo2 backbone, plain token cross-entropy) vs `engineering-integration`. **Resolved 2026-12-20 (user): changed to `engineering-integration`** (a data-construction recipe from known parts; no new structure, loss or inference procedure); overview figure removed. |
| `2610.03058` | concept scope / vocabulary gap | In scope only through singing copy-synthesis (the authors call reconstruction "evidence that the inferred parameters explain the signal"); DSP source-filter decoder fits no architecture term, so `architecture: []`, one concept (`singing`). Keep, or reject as analysis? **Resolved 2026-12-20 (user): kept** (trains and evaluates a synthesis component; the page already frames it as analysis as much as vocoder). |
| `2610.03390` | related_concepts / vocabulary gap | `self-supervised-speech` rests on MelMAE, a small mel masked autoencoder the authors pretrain on LJSpeech and use as the drift feature space (ablation shows it matters), not a standard SSL model such as HuBERT/WavLM. Also no architecture term for a drift decoder (`transformer-enc-dec` under the duration-model rule). **Resolved 2026-12-20 (user): `self-supervised-speech` dropped**, and `self-supervised` dropped from `training` (MelMAE is a self-trained single-dataset loss-feature encoder, not a general pretrained SSL representation). |
| `2610.05215` | related_concepts | `self-supervised-speech` from frozen WavLM-Large and wav2vec 2.0 CTC used as training losses (ablation in Table 3), auxiliary to the watermark modules. Kept. **Resolved 2026-12-20 (user): dropped** (WavLM and wav2vec 2.0 serve only as speaker-verification and ASR losses; a metric used as a loss is still a metric). |
| `2607.03666` | related_concepts | `self-supervised-speech` qualifies (HuBERT units and emotion2vec are core inputs) but was left out at the six-slug cap in favour of `diffusion-tts` and `subjective-evaluation`. **Resolved 2026-12-20 (user): no change** (HuBERT units come with the inherited DurFlex-EVC backbone; the other five slugs are required and `subjective-evaluation` adds a new MOS-I protocol variant). |
| `2610.06817` | field_significance | `engineering-integration` vs `architectural-novelty`: the training-free phase-locking post-filter is arguably a new inference procedure. **Resolved 2026-12-20 (user): kept `engineering-integration`** (identity phase locking moved into an iSTFT decoder; a fix at the end of a distillation recipe, not the main contribution). |
| `2609.18677` | field_significance | `architectural-novelty` (audio-token-merging RL loss) vs `engineering-integration` (GRPO-style RL transferred from text LLMs, the paper's own framing); the merging loss shows only a small single-run gain. **Resolved 2026-12-20 (user): kept `architectural-novelty`** (main session had recommended `engineering-integration`). |
| `2607.10162` | scope | Not ingested: speech-LM perception study (bouba/kiki), text outputs only. Reject under the curiosity-paper precedent, or accept as a speech-LM evaluation? **Resolved 2026-12-20 (user): rejected** (curiosity-paper precedent; `raw/pipeline_log.md` 2026-12-20). |
| `2610.09448` | field_significance | `architectural-novelty` (decoupled mask-and-replace training with mask-only sampling, adapted from D3RM) vs a controlled-analysis reading. Main session: keep (a new training objective on an unchanged backbone). **Resolved 2026-12-21 (user): keep `architectural-novelty`.** |
| `2608.16235` | task | `VC`: conversion is a downstream test of the tokenizer (reference-conditioned de-tokenizer), scored with WER/CER, SIM and speaking rate against VC baselines (X-VC, CosyVoice3 VC). Main session: keep (compared against dedicated VC systems on VC metrics). **Resolved 2026-12-21 (user): keep the `VC` task tag.** |
| `2610.12993` | concept scope | `disentanglement` rests on a data-driven mechanism (VC-built pseudo targets, ablated against GRL), not a loss, adversarial or factorization objective. Main session: keep (explicit training mechanism with ablation). **Resolved 2026-12-21 (user): keep `disentanglement`; rule extended to ablated data-construction mechanisms.** |
| `2609.29889` | field_significance | moderate vs high: claims the first variable-length NAR zero-shot TTS, but results are only competitive (SIM-o lags; 10K h English). Main session: keep moderate. **Resolved 2026-12-21 (user): keep moderate.** |
| `2610.16276` | field_significance | `empirical-benchmark` for a "what matters" study that also proposes a modified flow-matching DPO objective (time distribution, reference conditions with LoRA off, shared pair noise). Main session: add `architectural-novelty` (new training objective rule). **Resolved 2026-12-21 (user): added `architectural-novelty` (type now `[empirical-benchmark, architectural-novelty]`).** |
| `2610.19499` | field_significance | low/`engineering-integration` (GRN and HBQ transferred from visual synthesis; GRN loses the controlled Table 4 comparison) vs `architectural-novelty`. Main session: keep. **Resolved 2026-12-21 (user): keep low / `engineering-integration`.** |
| `2610.19553` | field_significance | `architectural-novelty` for a training-free inference procedure (cache window plus prompt attention bias) vs `engineering-integration`. Main session: keep (the definition names a new inference procedure). **Resolved 2026-12-21 (user): keep `architectural-novelty`.** |
| `2610.19774` | concept scope | `prosody-control` for prosody cloning through a dedicated long-prompt encoder, no explicit user control. Main session: keep (prosody reproduction is the evaluated target). **Resolved 2026-12-21 (user): keep `prosody-control`.** |
| `2610.21143` | field_significance | `architectural-novelty` (post-hoc decoupling of generation and synthesis token spaces) vs `engineering-integration` (speech-token BPE and vocabulary extension have prior work). Main session: keep. **Resolved 2026-12-21 (user): keep `architectural-novelty`.** |
| `2610.21452` | concept scope | `self-supervised-speech` omitted: the causal SPEAR SSL encoder feeds only the gesture-expression generator, not speech. Main session: keep omitted (speech-side tags only). **Resolved 2026-12-21 (user): keep `self-supervised-speech` omitted (the SSL encoder feeds only the gesture-expression generator).** |
| `2610.27403` | field_significance | `[empirical-benchmark, engineering-integration]` for intonational-tune steering (causal localization plus known difference-of-means steering). Precedents differ: SteerSpeech `2610.10415` is `architectural-novelty`; the authors' codec-probing page `2603.14035` is `negative-result` + `conceptual-contribution`. Kept as written. **Resolved 2026-12-24 (user): keep `[empirical-benchmark, engineering-integration]`** (SteerSpeech trains a new steering transform; this paper uses plain difference-of-means with no training, and the localization finding overturns no widely held belief). |
| `2607.08409` | vocabulary gap | Better Call GRPO (an LLM-based ASR trained only on Qwen3-TTS speech; user-accepted in triage): `architecture: []`, `task: [TTS]` as nearest tag, related_concepts `[rlhf-speech, spoken-language-model]`. Precedent `2506.04077` is tagged by its TTS system (`autoregressive-LM`, zero-shot-tts, speaker-adaptation, evaluation-metrics). Kept as written. **Resolved 2026-12-24 (user): keep as written** (Qwen3-TTS is used as is through the authors' earlier pipeline, while the precedent's XTTSv2 voice-cloning stage is one of its own method components). |
| `2609.29768` | field_significance | `empirical-benchmark` vs `architectural-novelty`: new weight-reuse layouts inside F5-TTS Small, but the sharing mechanisms are borrowed (Universal Transformers, ALBERT, Subformer) and the contribution is the controlled comparison. Kept as written. **Resolved 2026-12-24 (user): keep `[empirical-benchmark]`** (borrowed sharing mechanisms; the comparison is the contribution). |
| `2610.29150` | concept scope | Main session removed `self-supervised-speech` (no generator consumes the SSL representations) and `subjective-evaluation` (45 listeners rated filtered natural speech, not system output). related_concepts now `[evaluation-metrics, neural-codec]`. Confirm. **Resolved 2026-12-24 (user): `self-supervised-speech` restored** (the concept's claims on layer specialization and speaker leakage cover probing studies; consuming the features in a generator is not its test), with a Wiki Connections bullet; **`subjective-evaluation` stays removed** (listeners rated filtered natural speech; the metric-validity finding is under `evaluation-metrics`). |
| `2610.29345` | concept scope / field_significance | (a) `speaker-adaptation` kept for training-free activation steering of a frozen model toward a target speaker; (b) type `[negative-result]`, alternatives `empirical-benchmark` or `conceptual-contribution`. Kept as written. **Resolved 2026-12-24 (user): keep as written** (inference-time steering toward a target speaker is a speaker-specific update; the result counters choosing steering sites by probe accuracy). |
| `2610.29351` | task / concept scope | `VC` task dropped (no dedicated VC system; Seed-VC only builds the accent-free anchor and the cascade baseline), `voice-conversion` kept in related_concepts because VC-built anchors are part of the method. Kept as written. **Resolved 2026-12-24 (user): keep as written** (no dedicated VC system, so no `VC` task; the VC-built anchor conditions one guidance branch and the TTS→VC cascade is a measured comparison). |
| `2610.32042` | concept scope | X-Dubbing: `rlhf-speech` and training `RLHF` kept for DPO on a text-output translator with preferences scored on the synthesized speech; `zero-shot-tts` dropped at the cap of 6. Kept as written. **Resolved 2026-12-24 (user): keep as written** (the translator is a spoken-language model tuned on speech-level preferences, within the concept's scope; zero-shot cloning is inherited from X-Voice and stays in `conditioning`). |
| `2026.emnlp-main.202` | concept scope | TTS-Hub: `autoregressive-LM` + `autoregressive-codec-tts` for Parler-TTS, which the paper describes only as Transformer-based (tagged by corpus convention); alternatives `transformer-enc-dec` or omit. Kept as written. **Resolved 2026-12-24 (user): architecture tags kept** (Parler-TTS's own page `2402.01912` carries the same tags); **`instruction-conditioned-tts` added** (text-prompted backbones, natural-language prompting baseline, composition limits) and a Wiki Connections bullet for `[[2402.01912|Parler-TTS]]`. |
| `2026.emnlp-main.267` | concept_scope, field_significance | EmbodiChat. The contribution is talking-face generation driven by a frozen GPT-SoVITS's acoustic tokens, plus a chunked streaming vocoder decode. The speech output is never evaluated (no MOS, WER or speaker similarity), only TTFA/RTF latency. Changes: the agent set `task: [TTS]` (metadata `[TTS, SCA]`; no speech input is described, the dialogue path is measured only for latency). At QC the main session dropped `autoregressive-codec-tts` (frozen backbone reused unchanged; `interspeech-2026-0919` rule), leaving `related_concepts: [streaming-tts]`. Open: (a) is `moderate` too high with no speech evaluation? Recommendation: `low`. (b) Scope was confirmed at pre-flight (speech-side only); re-confirm. **Resolved 2026-12-24: user set the level to `low`.** |
| `2026.emnlp-main.2700` | concept_scope | MENASpeechBank. The agent tagged `zero-shot-tts` for off-the-shelf XTTS-v2 single-reference cloning, whose output is measured (WER, NISQA, speaker similarity against human re-recordings). The paper never states that the reference speakers are unseen, and MSA references come partly from public QASR. The main session removed it at QC (`2606.05367` rule: unseen status cannot be established), leaving `related_concepts: [spoken-language-model]`. The agent also set `task: [TTS, SCA]` (metadata `[TTS]`), because the paper LoRA-fine-tunes Qwen2.5-Omni and benchmarks audio LLMs on the spoken turns. Recommendation: keep both changes. **Resolved 2026-12-24: user accepted as written.** |
| `2026.emnlp-main.378` | field_significance, concept_scope | Sparse emotion-control circuit (frozen IndexTTS2 plus LLaSA-1B; no weights updated). The agent set `[conceptual-contribution, evaluation-contribution]` and kept it at QC. `conceptual-contribution` excludes primarily experimental papers, and this one is experimental, but the SAE emotion-control precedent `2606.01479` carries it; `evaluation-contribution` fits the two new pair-relative intervention scores. `evaluation-metrics` was omitted (the scores are internal intervention readouts, not validated against human judgment). LLaSA-1B is evaluated but absent from the reference list; linked to Llasa `2502.04128` as an evaluated system. Recommendation: keep as is, or swap `conceptual-contribution` for `empirical-benchmark` as for Where Does Timbre Hide `2610.29150`. **Resolved 2026-12-24: user swapped to `[empirical-benchmark, evaluation-contribution]` (experimental paper; Where Does Timbre Hide `2610.29150` precedent).** |
| `2026.emnlp-main.381` | concept_scope, field_significance | Unlocking the Spoken Style (written-to-spoken text rewriting; a narrow accept as a TTS text front-end). No speech is synthesized. The agent left `related_concepts` empty. The main session added `fine-tuning` with a bullet under the 2026-12-13 empty-list rule (the paper compares SFT/LoRA/IA3 with its lightweight intervention); the vocabulary gap is a candidate for the Tag Schema Audit (Text Front-End concept). The agent's significance is `moderate`, typed `[dataset-contribution, architectural-novelty]`. Recommendation: `low`, since the contribution to speech generation is indirect and only text is evaluated. **Resolved 2026-12-24: user set the level to `low`.** |
| `2026.emnlp-main.406` | concept_scope | BiMTokenizer. §5.3 and Appendix E train the paper's own Qwen3-0.6B AR TTS on a TTS-oriented tokenizer variant (en+zh training, zero-shot prompt cloning on Seed-TTS-Eval en/zh). The agent kept only `autoregressive-codec-tts`, leaving out `zero-shot-tts` and `multilingual-tts` as a secondary feasibility probe. The main session added `autoregressive-LM` to `architecture` so it agrees with that slug. Open: should the downstream TTS also earn `zero-shot-tts` and `multilingual-tts`? By the literal rules it would. Recommendation: keep as is (cap 6 would allow them, but the TTS is a probe, not the contribution). **Resolved 2026-12-24: user accepted as written.** |
| `2026.emnlp-main.737` | concept_scope (vocabulary gap) | FlexLTS, lip-to-speech: `task: [TTS]` is the standing no-text-input fallback (flagged per rule). The agent tagged `self-supervised-speech` for the frozen AV-HuBERT Large lip encoder; the main session removed it with its bullet (visual-stream SSL does not count, HoliDubber `2606.09098`, user 2026-10-31). Now `related_concepts: [flow-matching, subjective-evaluation]`. Recommendation: keep. **Resolved 2026-12-24: user accepted as written.** |
| `2026.findings-emnlp.1120` | concept_scope | Multi-neighbor token prediction (MNCE). The agent left out `subjective-evaluation` because no rater pool is described. The main session added it with a bullet: the paper labels its MOS/SMOS study "(2) Subjective evaluation", separately from automatic UTMOS. Kept the agent's `zero-shot-tts` (training on LibriTTS 960h/Emilia; test on LibriSpeech-PC test-clean and SEED test-en). Kept `neural-codec` (§2 measures codec reconstruction under nearest-neighbour token swaps; three codecs compared). Recommendation: keep all four. **Resolved 2026-12-24: user accepted as written.** |
| `2026.findings-emnlp.1437` | concept_scope | MP-Bench. The agent tagged `subjective-evaluation` for 13 annotators rating 280 agent responses as transcripts (the main-session prompt note had said "audio or responses", which misled it). The main session removed the tag with its bullet: humans rating transcripts do not count (F-Actor `2026.findings-acl.242`, Self-EmoQ). Kept `evaluation-metrics` (the GPT-5 judge is validated against human labels, κ 0.646). DuplexCascade `2603.09180` is linked as a Table 3 row although absent from the reference list. Recommendation: keep. **Resolved 2026-12-24: user accepted as written.** |
| `2026.findings-emnlp.2182` | concept_scope | EVA-Bench. The main session removed `speech-to-speech` with its bullet: the paper only scores existing agents, and only `spoken-language-model` is exempt from that rule. It added `subjective-evaluation`: human linguists label agent output audio for Speech Fidelity to validate the judge (STEB `2606.25529` precedent); the agent had read this as label-building. Correction to the pre-flight note: the Anthology PDF lists all 13 authors, the same as arXiv; the fetched `authors` field holds 10 (`authors_full` 13). Recommendation: keep. **Resolved 2026-12-24: user accepted as written.** |
| `2026.findings-emnlp.254` | concept_scope | SEAM. The agent flagged its own `diffusion-tts`; the main session removed it with its bullet. The VibeVoice diffusion head is frozen and reused unchanged, and SEAM's contribution is the text-token embedding initialization, an input pathway (`interspeech-2026-0919` rule). `diffusion` stays in `architecture`; `autoregressive-codec-tts` stays (the AR backbones are fine-tuned). Recommendation: keep. **Resolved 2026-12-24: user accepted as written.** |
| `2026.findings-emnlp.296` | concept_scope | S2M-Inject. (a) `multilingual-tts` left out by the agent: training is a 1:1 Chinese/English pool on a language-balanced test set, but results are not broken out by language. (b) `instruction-conditioned-tts` kept: natural-language instructions control the music around the cloned singing voice, and adherence is measured in Table 4, but this is music-style instruction rather than speech-style. Recommendation: keep both as written. **Resolved 2026-12-24: user accepted as written.** |
| `2026.findings-emnlp.997` | concept_scope | LoSATok. The agent flagged `flow-matching`: the flow-based DiT is UniFlow-Audio's harness, but the authors train it themselves for the TTS evaluation, and the paper's central claim is latent learnability for that generator. Kept, since a component the authors train keeps its slug (`interspeech-2026-2150` rule). The main session added `flow-matching` to `architecture` to match. Recommendation: keep. **Resolved 2026-12-24: user accepted as written.** |
| `2610.34408` | concept_scope | LeanTTS. The agent left out `speaker-adaptation` and `fine-tuning`. Preset-voice customization uses eight speaker tokens that are learned jointly in training (about 300 h per language per speaker, Table 1). There is no adaptation step after training. Recommendation: keep both out. **Resolved 2026-12-24: user accepted as written.** |
| `2610.34688` | concept_scope | STIA. (a) The page has `task: [TTS]`, but the filter-assigned metadata `task` is `[TTS, VC]`. The paper generates attacker-chosen text in a leaked speaker's voice. It never converts a source utterance, so under the strict VC rule it is not a VC system. Metadata left unchanged. (b) `zero-shot-tts` is applied: the speakers are unseen (speaker-disjoint Emilia split), but the prompt is a leaked frontend representation of a 3 s reference, not reference audio. (c) The agent wondered whether the type should be `architectural-novelty` (format-agnostic leak encoder) rather than `[engineering-integration, empirical-benchmark]`. Recommendation: keep as written. **Resolved 2026-12-24: user kept the page tags and aligned the metadata `task` to `[TTS]` (also `2610.37912` to `[evaluation]`).** |
| `2610.34807` | field_significance | ImageTTS. The type is `[engineering-integration]`, because the FLUX.2 DiT, the flow-matching objective and the infilling formulation are all inherited. The new part is the cross-modal recipe (a pseudo-RGB mel through a frozen image VAE) plus the transfer analysis, which could be read as `architectural-novelty`. That reading would also justify the Figure 2 diagram. The page cites MELLE as `2025.acl-long.65`; MELLE is a known double page (BACKLOG). Recommendation: keep. **Resolved 2026-12-24: user accepted as written.** |
| `2026.salma-1.1` | concept_scope | TurnStyle. (a) Corpus fit: the system predicts style-prompt text for instruction-guided TTS from dialogue context. It never synthesizes or evaluates speech; every metric compares the generated prompt text with gold descriptions. The page is written, with a `[!warning]` on this, but it may be out of scope. Precedent: TTS-tooling papers with zero speech metrics are accepted case by case. (b) `related_concepts` holds only `self-supervised-speech` (WavLM feeds the dialogue encoder of a text generator). `instruction-conditioned-tts` is left out because no TTS is run. (c) The main session removed `autoregressive-LM` from `architecture` (a frozen Llama decodes from a trained prefix). Recommendation: keep the page; consider adding `instruction-conditioned-tts` as the closest concept. **Resolved 2026-12-24: user kept the page (narrow accept as a TTS front-end, like `2026.emnlp-main.381`) and added `instruction-conditioned-tts` with a bullet.** |
| `2608.02673` | concept_scope | dots.tts.edit. (a) Vocabulary gap: there is no `speech-editing` concept slug, so this multi-attribute editing model plus benchmark (and SpeechEdit `2601.12480`, AuK, Step-Audio-EditX, SpeechEditBench) has no direct concept home. Decide whether to add one. (b) `instruction-conditioned-tts` left out: edits are structured XML, although the emotion tag takes a free-text `desc`. (c) The metadata `authors` field lists 9 names; the PDF lists 10, adding Shuai Wang (Nanjing University). The page follows the PDF; metadata left unchanged. Recommendation: keep the tags; consider a `speech-editing` slug. **Resolved 2026-12-24: tags kept as written. `speech-editing` was added, then reverted the same day: concept changes wait for the quarter gate, so it is recorded in BACKLOG "Candidate Concepts and Tags". The metadata author list was fixed (Shuai Wang added before Kai Yu, per the PDF).** |
| `2610.29123` | concept_scope | Mandarin character-level prosody. `neural-codec` kept: the paper's own analysis compares how robust four existing tokenizers (CosyVoice2, BiCodec, DualCodec, TaDiCodec) are to prosody markers. The tokenizers are not the authors' own, but codec behaviour is an analysed result. DualCodec is linked as `interspeech-2025-0468`, the version cited (a known double page). Recommendation: keep. **Resolved 2026-12-24: user accepted as written.** |
| `2026.mint-1.6` | concept_scope | MINT VAP turn-taking. `related_concepts: [self-supervised-speech]` only (frozen CPC encoder); no corpus paper is cited. Turn-taking precedent tags are inconsistent: Triadic VAP `interspeech-2025-2660` carries `spoken-language-model` and `speech-to-speech`, which the current strict rules would not allow (no LLM; not dialogue generation, S2ST or a cascade). Consider a turn-taking concept slug or a review of the precedent. Recommendation: keep as written. **Resolved 2026-12-24: user deferred concept changes to the quarter gate. The page stays as written; a `turn-taking` candidate (with the Triadic VAP cleanup) is recorded in BACKLOG "Candidate Concepts and Tags", to revisit before the Q4 2026 manifest freeze.** |
| `2610.39885` | date | AKDQ (IEEE SPL, preprint page with the italic note). `published_date` stays 2026-10-29 (arXiv) until the IEEE Xplore Early Access date is read; Crossref gives the year only. Either date is in Q4. Action for the user: read the Early Access date, then set `journal_date`/`published_date` before Q4 integration freezes. **Resolved 2026-12-24: the user read the IEEE Xplore Date of Publication, 16 October 2026. `journal_date` and `published_date` set to 2026-10-16 in metadata and on the page (stays Q4).** |
| `2610.40372` | field_significance | Audio-prompt selection. The type `[empirical-benchmark, architectural-novelty]` comes with `architecture: []`: the novelty is a new training signal (learning prompt rankings from synthesis outcomes) for a small 1.4M-parameter ranker over frozen Whisper, with all TTS systems frozen. It fits the rule "a new training objective is architectural-novelty", but there is no generator architecture. Alternative: `[empirical-benchmark, engineering-integration]`. MELLE cited as `2025.acl-long.65` (known double page). Recommendation: keep. **Resolved 2026-12-24: user accepted as written.** |
| `2607.23811` | concept_scope | Apple decoupled temporal-depth "DiT". (a) It is an autoregressive RVQ-token generator with DiT-style adaLN conditioning and a cross-entropy objective, with no diffusion objective (verified in the PDF), so `architecture: [autoregressive-LM]`. (b) `task: [TTS, codec]` and `neural-codec` are kept: the authors evaluate their semantic-to-RVQ detokenizer as a codec (Table 4 vs Mimi, ABX), although they do not build or describe the RVQ codec or the waveform decoder. Recommendation: keep. **Resolved 2026-12-24: user accepted as written.** |
| `2611.02602` | concept_scope | ASR-encoder prosody for end-of-turn detection. `related_concepts: [self-supervised-speech]` is earned only by the §III-D replication, where the detector reads off-the-shelf wav2vec2-base layers; the main study uses a supervised Zipformer. No other slug fits (no turn-taking concept; see the `2026.mint-1.6` row). Type `[negative-result]`. Recommendation: keep. **Resolved 2026-12-24: user deferred concept changes to the quarter gate. The page stays as written; a `turn-taking` candidate (with the Triadic VAP cleanup) is recorded in BACKLOG "Candidate Concepts and Tags", to revisit before the Q4 2026 manifest freeze.** |
| `2611.04282` | related_concepts | Six-slug cap: `neural-codec` dropped although the two-stage semantic speech tokenizer is a core contribution (collision-rate study, Table 5; tokenizer ablation, Table 9); kept `multilingual-tts` (zh/en training, cross-lingual CV3-Eval) and `zero-shot-tts`. Also dropped at the cap: `disentanglement`, `rlhf-speech`. Main session: keep as written. **Resolved 2026-12-25: user accepted as written (all six slugs justified at the cap).** |
| `2611.06403` | vocabulary gap | Ruby-OPD: Japanese pronunciation (Ruby/polyphone) control has no slug, so the page carries only `flow-matching`. `zero-shot-tts` left out (the paper never states that the JVS prompt speakers are unseen in training); `prosody-control` out of scope. Main session: keep as written; ID added to the BACKLOG "Text Front-End Concept" candidate (quarter gate, no mid-ingestion slug). **Resolved 2026-12-25: user accepted as written (`zero-shot-tts` omitted: JVS prompts, unseen status not established; consistent with RSE-TTS under the clarified rule).** |
| `2612.02468` | vocabulary gap | Swarlekha (LoRA adaptation of Chatterbox to Nepali): no slug covers low-resource language adaptation (`multilingual-tts` needs more than one evaluated language). Main session removed `flow-matching` from `architecture` (S3Gen frozen; TransDubber precedent) and added a BACKLOG candidate "Low-resource language adaptation". Keep as written otherwise. **Resolved 2026-12-25: user accepted as written (parked in the BACKLOG language-expansion candidate).** |
| `2026.findings-aacl.121` | concept scope | BAEmpEval: `subjective-evaluation` rests on three human raters building gold empathy labels for natural, scripted and TTS-generated (AvaMERG) spoken responses, with agreement analysis, not a listening test of a generation system (borderline). Only two slugs (`evaluation-metrics`, `subjective-evaluation`); the agent suggests an audio-LLM-as-judge candidate for the gate. Main session: keep as written. **Resolved 2026-12-25: user accepted as written.** |
| `2026.findings-aacl.78` | vocabulary gap | Audio editing survey: speech editing (its core speech topic) has no slug; tagged backbone, instruction and evaluation slugs it covers. ID added to the BACKLOG `speech-editing` candidate. Page author list follows the PDF (16 authors; metadata `authors_full` omits Ruiqi Li, left as fetched). Main session: keep as written. **Resolved 2026-12-25: user approved the author fix; Ruiqi Li added as 7th author to metadata `authors_full` and `authors` (first 10, per the fetcher cap).** |
| `2611.08251` | concept scope / field_significance | VoxCanvas-41M: speech editing has no slug, so `instruction-conditioned-tts` stands in, although the instructions are mostly templated content edits plus nonverbal insertion and deletion (stretches the scope note). Level moderate vs high (about 20 times the prior public dataset, modest fine-tuning gains). ID added to the BACKLOG `speech-editing` candidate. Main session: keep as written. **Resolved 2026-12-25: user accepted as written (moderate).** |
| `2611.09057` | concept scope | Short-response selection (backchannels synchronized with VAP timing): turn-taking is the core topic but has no slug, so only `self-supervised-speech` (frozen Japanese HuBERT features, as for `2026.mint-1.6` and `2611.02602`). Outputs never evaluated as speech (offline objective tests on CEJC). ID added to the BACKLOG `turn-taking` candidate. Main session: keep as written. **Resolved 2026-12-25: user accepted as written (parked in the `turn-taking` candidate).** |
| `2611.10162` | source mismatch | M5-TTS: the arXiv abstract (metadata) reports "a 10-listener evaluation", but the only arXiv version (v1, the PDF on disk, 19 pages) has no listening test, only the internal VoiceJudge preference model (Tables 5-6). The page follows the PDF: no human MOS, no `subjective-evaluation`. Metadata left as fetched. Main session: keep as written; recheck if a v2 appears. **Resolved 2026-12-25: user accepted as written; metadata left as fetched; BACKLOG item added to re-check if v2 appears.** |
| `2611.11179` | field_significance / vocabulary gap | Guidance at pure noise (FSU): moderate vs high (mechanistic analysis plus a training-free fix on four decoders; at two steps FSU coincides with the guidance-interval rule). Few-step guidance/sampling has no slug (BACKLOG "Other gaps": efficient synthesis), so `[flow-matching, zero-shot-tts]` only. Main session: keep as written. **Resolved 2026-12-25: user accepted as written (moderate).** |
| `2607.15755` | concept scope | AuEmoChat: `spoken-language-model` omitted. The AR LM consumes dialogue-history speech tokens but its job is TTS of given text. Precedent is split: same-group Chain-Talker `2025.findings-acl.101` and UniTalker `2508.04585` carry `spoken-language-model`. Main session: keep omitted pending a decision (four slugs, room for a fifth). First ACM MM 2026 camera-ready card (rule in "Pre-flighted queue: batches 26-31"). **Resolved 2026-12-25: user approved adding `spoken-language-model` (the paper's LLM reads dialogue-history speech tokens; now consistent with FacialTalker, Chain-Talker and UniTalker). Page edited, health check PASS. Conversational TTS concept candidate added to BACKLOG.** |
| `2607.24430` | concept scope | FacialTalker (Let Me Look at You): `spoken-language-model` included (adapted Qwen2.5-0.5B LM consumes tokenized user dialogue-history speech), the opposite call to AuEmoChat `2607.15755` on the same question. Same group, as are Chain-Talker and UniTalker (both carry it). Decide both pages together; including it on AuEmoChat would match three of four. **Resolved 2026-12-25: user accepted as written (AuEmoChat aligned to it).** |
| `2607.26541` | vocabulary gap | Prosody-driven jailbreaks (accepted in triage): one slug, `spoken-language-model` (the object of study is speech LMs consuming external speech). Speech-LM safety and adversarial robustness has no slug; candidate for the gate together with the BACKLOG "Other gaps" list. Azure TTS stimuli earn no TTS concepts. Main session: keep as written. **Resolved 2026-12-25: user accepted as written; speech-LM safety added to BACKLOG "Other gaps" (with audio-LLM-as-judge from BAEmpEval).** |
| `2611.12501` | concept scope | Text grouping in simultaneous speech translation (accepted in triage): `streaming-tts` for the paper's own incremental-synthesis timing experiments (per-update vs grouped requests; CosyVoice 3 continuing text input). `streaming-tts` has no written scope note (only listed in `config/health_check.yaml`). `speech-to-speech` for the StreamAtt-to-TTS cascade it runs. Main session: keep as written. **Resolved 2026-12-25: user accepted as written; `streaming-tts` scope note added to the BACKLOG gate list.** |
| `2611.10035` | concept scope | Ninada: `multilingual-tts` excluded (12 languages from 24 separately trained single-language VITS checkpoints behind a router; no system trained across languages). Two slugs (`streaming-tts`, `gan-vocoder`). Main session: keep (strict reading of the rule). **Resolved 2026-12-25: user accepted as written; language-expansion framing added to the BACKLOG low-resource candidate (Ninada as a test case).** |
| `2611.13875` | vocabulary gap | DialInstruct-TTS: span-level revision across turns (masked flow inpainting with latent clamping) is speech editing, which has no slug. ID added to the BACKLOG `speech-editing` candidate. `flow-matching` kept: the backbone is frozen, but a trained ControlNet branch copied from its DiT blocks injects the controls. Main session: keep as written. **Resolved 2026-12-25: user accepted as written (parked in the `speech-editing` candidate).** |
| `2611.14043` | concept scope | ESDCodec: `gan-vocoder` for a GAN-trained codec decoder with a vocoder-derived subband condition network (does the scope note cover codec decoders?). `disentanglement` left out (no ablation removes the SSL distillation). DualCodec linked as `interspeech-2025-0468` (the cited version; the DualCodec duplicate pair is already a BACKLOG item). Main session: keep as written. **Resolved 2026-12-25: user approved dropping `gan-vocoder` (DAC's adversarial loss reused unchanged; the subband network is not adversarial; 2026-10-24 rule). Slug and its Wiki Connections bullet removed; `GAN` stays in architecture.** |
| `2611.14774` | concept scope | An LLM Is All You Need: full-duplex floor control (pause, yield and onset tokens; frame-level state machine) is the core subject but has no slug yet; added to the `turn-taking` BACKLOG candidates. Also tagged `streaming-tts` and `autoregressive-codec-tts` for the trained frame-synchronous Mimi-token talker. Main session: keep as written. **Resolved 2026-12-25: user accepted as written.** |
| `2611.15464` | concept scope; metadata | RSE-TTS: `zero-shot-tts` applied on the standard cloning benchmarks (Seed-TTS, CV3-eval, MiniMax), but the paper never says those speakers are absent from its in-house training data. Only two slugs (no padding). The main session linked MOSS-TTS-Local-Transformer to `2603.18090`, which describes that 1.7B system. The metadata `authors` list leaves out the 11th author, Youhai Jiang (page 1 lists 11); the page uses the full list. Decide: fix the metadata author list? **Resolved 2026-12-25: metadata author list was already correct (`authors` is the fetcher's first-10 cap; Youhai Jiang is in `authors_full`); no change.** **Also 2026-12-25: `zero-shot-tts` kept; standard cloning test sets count as unseen-speaker evidence (rule added to docs/ingest-protocol.md).** |
| `2611.16525` | concept scope | ZONOS3-Mini: the main session changed `task` to `[TTS, codec]` (the paper trains and evaluates its own ZAC-1 codec, Tables 1-2; metadata already had both). `GAN` architecture and `gan-vocoder` left out for the adversarially trained codec (related_concepts at the cap of 6). `multilingual-tts` rests on four-language post-training plus evaluation in 35 and 20 languages (pre-training languages not stated). Main session: keep as written. **Resolved 2026-12-25: user approved adding `GAN` to `architecture` (and the index row) without the `gan-vocoder` slug, per the 2026-10-24 rule; otherwise accepted as written.** |
| `2611.19030` | concept scope | Speaker diversity in instruction-guided TTS: bias and fairness audits have no slug, so they were added as a new BACKLOG candidate (with `2610.09831`). Two slugs only (`instruction-conditioned-tts`, `evaluation-metrics`; the latter for the speaker-encoder calibration). The overlapping-author pages `2609.24163` and `2610.09831` are not cited, so not linked. Main session: keep as written. **Resolved 2026-12-25: user accepted as written.** |
| `2611.19145` | concept scope | Cross-token transfer for non-verbal TTS: the main session removed `flow-matching` from `architecture` (the CosyVoice 2 flow decoder is frozen; frozen-decoder precedent). `emotion-synthesis` stands in for non-verbal vocalization, as on SynParaSpeech and NVSpeech; a non-verbal candidate was added to BACKLOG. NVBench `2604.16211` is linked, though the paper cites it as "NVV-SuperBench" (arXiv ID and authors match). Main session: keep as written. **Resolved 2026-12-25: user accepted as written.** |
| `2611.19787` | field significance; concept scope | Rethinking post-training: `architectural-novelty` rests on the context-conditioned self-distillation (OPSD) objective; DPO and GSPO are existing methods applied as given, so `engineering-integration` is also defensible. `emotion-synthesis` applied for expressiveness inferred from text (no emotion labels or controls). The overlapping-author pages are not cited, so not linked. Decide: keep the type? **Resolved 2026-12-25: user accepted as written (`architectural-novelty`: a new training objective meets the definition; `engineering-integration` excludes new training methods).** |
| `2609.26255` | concept scope | SceneTTS-Bench: `emotion-synthesis` tagged because the benchmark's own UAR metric measures emotional expressiveness of TTS output (False Resonance precedent: evaluating how to measure a concept earns it). Main session kept it. **Resolved 2026-12-26 (group A): user accepted keeping `emotion-synthesis` (measuring a concept earns it).** |
| `2612.28076` | concept scope | Text Judges: `subjective-evaluation` omitted; five raters listen to stimuli but judge text responses, and the 86.4% listener check validates stimuli, not system output (F-Actor precedent). Main session agrees. **Resolved 2026-12-26 (group D): user accepted leaving `subjective-evaluation` off (raters judge text responses, not system output).** |
| `2610.12474` | metadata | TTS-Q: the metadata abstract (hard-item calibration plus mixed-precision timestep schedule) does not match the v3 PDF (`arXiv:2610.12474v3`, coverage-guided calibration plus speaker identity distillation); metadata `authors` has 10 names, the PDF 12. Page follows the PDF. Refresh the record from the arXiv API? **Resolved 2026-12-26 (group F): no change. The arXiv API v3 record (re-checked) has the same abstract as metadata, so the mismatch is between the authors' arXiv abstract and their own v3 PDF, not a stale record; `authors` is capped at 10 by design and `authors_full` already lists all 12. Page follows the PDF.** |
| `2612.31279` | concept scope | Nepal G2P/TTS: `multilingual-tts` only under the language-coverage exception (separate monolingual VITS voices from one recipe, evaluated in four languages; Dhimal has no checkpoint), a thinner case than MMS. Keep or drop? **Resolved 2026-12-26 (group B): user accepted keeping `multilingual-tts` under the language-coverage exception.** |
| `2611.24094` | concept scope | 21Codec: `disentanglement` rests on the only ablation (21Codec-U), which removes the adversarial speaker classifier, formant-shift augmentation and speaker conditioning together; the speaker-probe drop (7.36% to 5.14%) cannot be attributed to the explicit mechanisms alone. Kept. Also `task: [codec]` (no TTS trained). **Resolved 2026-12-26 (group B): user accepted keeping `disentanglement` (explicit adversarial mechanism inside the ablated bundle).** |
| `2611.24125` | concept scope | Location Matters: `disentanglement` excluded although the paper is framed as voice-style disentanglement (fixed per-layer gates only, no loss or adversarial objective); `emotion-synthesis` kept on automatic arousal/valence evaluation; `architectural-novelty` for a gated-fusion module with fixed gates. **Resolved 2026-12-26 (group B): user accepted leaving `disentanglement` off (fixed gates are a conditioning layout).** |
| `2611.29226` | concept scope | Tenlai-TTS 2.0: `autoregressive-codec-tts` kept on an LLM TTS that predicts continuous latents rather than codec tokens (the slug's closest fit for LLM-based AR TTS; no continuous-AR slug exists). Keep, or drop and record as a vocabulary gap? **Resolved 2026-12-26 (group C): user accepted keeping `autoregressive-codec-tts` (DiTAR and VibeVoice precedent); continuous-latent autoregressive TTS added to BACKLOG "Candidate Concepts and Tags" at the user's request.** |
| `2611.30723` | concept scope | BiSAT: `self-supervised-speech` rests on the tokenizer encoder being initialized from a pretrained SSL model; no SSL representations are used as input or target after that. Keep or drop? **Resolved 2026-12-26 (group B): user accepted dropping `self-supervised-speech` (SSL weight initialization alone does not qualify; no SSL representations used as input, target or token space).** |
| `2611.13614` | field significance; vocabulary | Emilia2: `high` hinges on the full 229K-hour release, promised only upon acceptance (test set and pipeline released now; stated first in Limitations). Emilia2-NAR is a masked generative model with iterative parallel unmasking; no architecture tag fits, so it is untagged and described in prose (candidate for the BACKLOG tag list). `subjective-evaluation` dropped at the cap. **Resolved 2026-12-26 (group C, architecture part): user accepted adding `diffusion` to `architecture` and the index row (MaskGCT precedent, 2026-12-13). Group E: user accepted lowering to `moderate` (dataset value depends on a release promised only upon acceptance; raise again if released).** |
| `2611.33937` | concept scope | InstructTTS-OPD: `evaluation-metrics` rests on the paper's reward analysis (UTMOS language bias vs DNSMOS, a Qwen-Omni IF judge validated against Gemini rather than humans, ASR back-end comparison). No metric validated against human judgment. Keep or drop? **Resolved 2026-12-26: user accepted dropping `evaluation-metrics` (no metric validated against humans; the analysis only supports the training method).** |
| `2611.36091` | concept scope | TAPD: `instruction-conditioned-tts` on a speech-LLM student following explicit speaking-style instructions (UltraVoice emotion/speed/volume/composite); the scope note excludes agents following general instructions. Keep or drop? **Resolved 2026-12-26 (group B): user accepted keeping `instruction-conditioned-tts` (explicit speaking-style instructions are in scope).** |
| `2611.36104` | field significance | Prominence and boundary strength: `moderate` vs `low`; the structural change is two predictors copied from the duration predictor's design, evaluated objectively only on one French dataset, but the significance-tested guidance comparison is careful. Keep `moderate`? **Resolved 2026-12-26 (group E): user accepted keeping `moderate`.** |
| `2611.30927` | concept scope | SpeechSplice: `evaluation-metrics` rests on the PIB phoneme-level metric and the ASR-vs-listener disagreement analysis (Appendix H), secondary to a pronunciation-control method. Only two slugs; pronunciation control has no slug yet (BACKLOG front-end item). Keep? **Resolved 2026-12-26 (group A): user accepted keeping `evaluation-metrics` (ASR-vs-listener disagreement is a comparison with human judgment).** |
| `2611.29455` | organization; concept scope | PAWP-TTS: "Independent Researcher" although the acknowledgement thanks WiseYak for GPU compute, internal recordings, the teacher TTS and the ASR service (the paper calls the work "independent research by the author"). `evaluation-metrics` rests on the paper's circularity analysis and re-scoring with independent recognizers, not a new metric validated against humans. Keep both? **Resolved 2026-12-26 (group A, evaluation-metrics part): user accepted keeping `evaluation-metrics` (circularity finding about how TTS should be measured). Group F: user accepted keeping "Independent Researcher" (the paper states independent research; WiseYak credited as supporter).** |
| `2611.38447` | concept scope | CaDiS: six slugs at the cap (`streaming-tts`, `voice-conversion`, `diffusion-tts`, `flow-matching`, `zero-shot-tts`, `self-supervised-speech`); `subjective-evaluation` (Prolific listening tests) also qualifies and was dropped. `multilingual-tts` correctly omitted (Mandarin appendix results, training languages never stated). Keep the trade? **Resolved 2026-12-26 (group D): user accepted the slug trade as written (`self-supervised-speech` over `subjective-evaluation` at the cap).** |
| `2612.00824` | concept_scope | UTMOST. `self-supervised-speech` kept: the predictor's input is a fine-tuned WavLM's hidden states (SSL-MOS pattern), plus a frozen wav2vec2-based UTMOS22 feature. Near the "weight initialization alone" exclusion because WavLM is fine-tuned end to end, but its representations are the predictor's input, and UTMOS `2204.02152` and UTMOSv2 `2409.09305` carry the slug. Recommendation: keep. **Resolved 2026-12-27 (group C): user kept the slug.** |
| `2612.01343` | concept_scope | BA. `zero-shot-tts` kept: the study evaluates single-clip cloning of FLEURS speakers without adaptation, but the paper never states those speakers are unseen in the evaluated models' training data. Recommendation: keep (the evaluated task is zero-shot cloning). **Resolved 2026-12-27 (group D): user agreed with the zero-shot-tts call as written.** |
| `2612.01849` | field_significance | Dr.EMO. Type `[architectural-novelty, dataset-contribution]` at moderate: the de-biased reward is a new training objective on unmodified GRPO and backbone (standing-block rule), and the 8K human-filtered synthesized-utterance set is stated open-source. Alternative reading: `engineering-integration` plus an empirical finding. Recommendation: keep. **Resolved 2026-12-27 (group B): user kept the type as written.** |
| `2612.05410` | field_significance, concept_scope | Caesura. (a) Type `engineering-integration` (VALL-E/Moshi-style parts, looped transformer, CFG) vs `architectural-novelty` (new text-free-pretrain-then-read recipe and looped temporal core). Recommendation: keep `engineering-integration`. (b) `prosody-control` rests on a guided manner level (filler rate, liveliness; tempo shifts about 10%) and an inference-time pause-length limit: explicit controls, but not pitch/duration/rate directly. Recommendation: keep (explicit pause and tempo control). **Resolved 2026-12-27 (groups B and E): user kept both as written.** |
| `2612.05671` | concept_scope | EmoPilot. `zero-shot-tts` kept: the frozen IndexTTS2 backend clones from a speaker prompt, and test speakers are excluded from the retrieval pool and the FFN split; the paper does not say whether the Transformer's 60/20/20 pair split is speaker-disjoint (noted in Limitations). Recommendation: keep. **Resolved 2026-12-27 (group D): user agreed with the zero-shot-tts call as written.** |
| `2612.07804` | field_significance | VoXtream3. `moderate` vs `high`: 80 languages from a 0.47B full-stream model on 103.3k hours is a strong efficiency result, but components are largely inherited or unablated, most baseline numbers are copied, and there is no listening test. Recommendation: keep `moderate`. **Resolved 2026-12-27 (group A): user kept the significance level as written.** |
| `2612.08475` | concept_scope | Spero-1. `subjective-evaluation` omitted: the only human ratings of system output are the external Design Arena blind pairwise leaderboard (pre-RL clips, no CIs) and small informal internal checks. Recommendation: keep omitted (no listening test run or reported by the paper itself). **Resolved 2026-12-27 (group E): user kept as written.** |
| `2610.04826` | field_significance | EchoChat. `moderate` vs `high`: method, open 400K dataset and benchmark at NeurIPS, but gains are mostly on the authors' own LLM-judged benchmark and the generated speech is third on the audio score. Recommendation: keep `moderate`. **Resolved 2026-12-27 (group A): user kept the significance level as written.** |
| `2611.05638` | field_significance | VIPBench. `moderate` vs `high`: released large-scale human identity-perception benchmark that bears directly on speaker-similarity evaluation of TTS; the deciding factor would be uptake. Recommendation: keep `moderate`. **Resolved 2026-12-27 (group A): user kept the significance level as written.** |
| `2611.12527` | field_significance (main session) | WaveGen. Agent set `high` (`[!tip]`): single flow-matching model generating raw waveforms with zero-shot cloning, matching or beating multi-stage systems on Seed-en WER/SIM with public data. Against: the 680M headline model uses a different recipe from the ablations (mel x-loss, F5-TTS backbone), MOS intervals overlap, and Seed-zh CER and UTMOS trail several baselines. Recommendation: keep `high` (removes the intermediate-representation stage with evidence), or lower to `moderate` if the recipe mismatch weighs more. **Resolved 2026-12-27 (group A): user kept the significance level as written.** |
| `2611.18898` | field_significance, concept_scope | Facto. (a) `moderate` vs `high`: strong 12.5 Hz TTS gains and convergence theory, but mixed 25 Hz and spoken-LM results, English only. Recommendation: keep `moderate`. (b) No `SCA` / `spoken-language-model`: the speech LM is an OPT-125M trained from scratch on tokens (no adapted LLM consuming external speech), though the Kanade `2602.00594` page carries `SCA`. Recommendation: keep omitted (rule). (c) `zero-shot-tts` and `subjective-evaluation` both qualify but were cut at the six-slug cap. **Resolved 2026-12-27 (groups A, D and E): user kept `moderate`, the SCA omission and the cap trade as written.** |
| `2612.10275` | concept_scope (main session) | R2Sing. (a) `diffusion-tts` on a frozen ACE-Step backbone: the frozen-backbone rule (`interspeech-2026-0919`) removes slugs when the contribution sits elsewhere (EmoPilot this session), but here the contribution is a sampling-time intervention inside the diffusion process itself. Recommendation: keep. (b) `evaluation-metrics` rests on CDTS-Prob, a speaker-similarity score calibrated on GTSinger same/different-speaker distributions; it is not validated against human judgments, so it meets the precedent only as a methodology finding (domain-gap correction). Recommendation: drop, unless the calibration counts as a methodology finding. **Resolved 2026-12-27 (group E): `diffusion-tts` kept; `evaluation-metrics` and its Wiki Connections bullet removed (CDTS-Prob not validated against humans).** |
| `2612.12071` | concept_scope | Codec latents as flow-matching TTS targets. `neural-codec`: AudioDec is frozen, but the paper's subject is the codec latent space as a generation target, and it trains HiFi-GAN decoders on three codec latents plus a DAC bottleneck autoencoder. Recommendation: keep. (`self-supervised-speech` removed by the main session: HuBERT enters only through A-DMA's inherited alignment loss.) **Resolved 2026-12-27 (group E): user kept as written.** |
| `2612.12745` | concept_scope | CP-DSR. `self-supervised-speech`: the WavLM-large / wav2vec 2.0 frontend is CTC-fine-tuned, and its frame features (compressed) are the generator's input, so the SSL representation is used as input rather than only as initialization; UTMOST `2612.00824` (fine-tuned WavLM features) kept the slug this session. Recommendation: keep. **Resolved 2026-12-27 (group C): user kept the slug.** |
| `2612.13684` | field_significance | AmphionLive. `high` vs `moderate`: first released delegation-capable full-duplex corpus (55.8k hours, Table 11 open) and a full open stack, with an ablated yield head; but the model recipe largely integrates existing parts and it trails closed APIs on tool chains. Recommendation: keep `high`. **Resolved 2026-12-27 (group A): user kept the significance level as written.** |
| `2612.14317` | concept_scope | Writability. `evaluation-metrics` under the methodology-finding precedent (writability as a target-selection protocol; UTMOS ranks the codec opposite to listeners; recogniser choice changes rankings). It took the sixth slot, so `speech-to-speech` (full-duplex dialogue demonstrated, not the subject) is out. Recommendation: keep as written. **Resolved 2026-12-27 (group E): user kept as written.** |
| `2612.14602` | card, concept_scope | Health-communication TTS. (a) Names are printed surname-first ("Okenla AbdulQahhar Abimbola") with no self-citation to confirm; card reads **Okenla et al.** Recommendation: keep. (b) `multilingual-tts` omitted: a separate model per language on multilingual bases (single-language adaptation does not count, 2026-10-22). Recommendation: keep omitted. **Resolved 2026-12-27 (group E): user kept as written.** |
| `2610.25292` | concept_scope | Expert supervision PO. `zero-shot-tts` omitted: speaker-prompted students evaluated on LibriTTS test-clean and Seed-TTS Eval, but unseen-speaker cloning is never framed or analysed (the study is about preference objectives). Recommendation: keep omitted. **Resolved 2026-12-27 (group D): user agreed with the zero-shot-tts call as written.** |
| `2612.18324` | concept_scope | WaveRL. `task: [SCA]` only: the student also reads Seed-TTS-Eval sentences aloud, but only as a WER intelligibility check. Recommendation: keep `[SCA]`. **Resolved 2026-12-27 (group E): user kept as written.** |
| `2612.20156` | concept_scope | Irodori-TTS v5. (a) `self-supervised-speech`: WavLM-Large layer-23 features shape the generator's target latent through a cosine alignment loss in VAE training, adopted from Semantic-VAE `2509.22167` (which carries the slug); fits "target space" but unablated. (b) `instruction-conditioned-tts` and `prosody-control`: the model performs Voice/Style captions and rate tags, but the paper never evaluates them (page states this). Recommendation: keep all three. |
| `2612.20173` | concept_scope, vocabulary | Orpheus-Tajik-TTS. (a) Main session added `fine-tuning` (valid slug per protocol; the ingest skill's allowed `related_concepts` list omits it, so agents skip it): fix the skill list at wrap-up? (b) `speaker-adaptation` kept for the second-voice and multi-voice experiments, although the main subject is language adaptation (low-resource candidate, BACKLOG). Recommendation: keep both slugs; fix the skill list. |
| `2612.20609` | concept_scope, field_significance | LISTEN. (a) `spoken-language-model`: the judge is a fine-tuned Qwen2.5-Omni consuming external speech clips; SpeechJudge `iclr-2026-I9ED9VWZq6` and GSRM `2602.13891` carry the slug. (b) `moderate` vs `high`: controlled gains in human agreement and a working GRPO loop, but modest absolute agreement and no human evaluation of the trained TTS. Recommendation: keep both. |
| `2612.14337` | concept_scope | Cross-lingual voice-preservation evaluation. `subjective-evaluation` rests on 177 human pairwise voice-similarity judgments of S2ST outputs (one per comparison), presented as the authors' protocol but with no listener details, and kept only when consistent with ECAPA same-language preferences. Recommendation: keep (real human raters of system output). |
| `2612.21367` | concept_scope | EchoSeal. `gan-vocoder` and `diffusion-tts` (and `architecture: [GAN, diffusion]`) on frozen vocoders: the trained adapters inject residuals into the vocoders' intermediate features, so the contribution sits inside the backbone (frozen-backbone rule exception). Recommendation: keep. |
| `2612.21664` | concept_scope, field_significance | Fish Audio Realtime1-Mini. (a) `speech-to-speech`: the agent-level leaderboard scores include an undescribed Fish Audio TTS and the ATD turn detector outside the contribution. (b) `subjective-evaluation` omitted: the Arena score is third-party blind human preference over the full agent's audio. (c) `moderate` vs `high`: open 35B-A3B model with top leaderboard results, mostly existing components, no ablations. Recommendation: keep (a), keep (b) omitted, keep `moderate`. |
| `2611.25503` | concept_scope | Speech-scene joint LM. (a) `disentanglement`: source-specific distillation and reconstruction losses split speech and environment into separate token spaces, ablated in Table V against a single mixed stream (but the ablation swaps the whole codec); DAIEN-TTS `2509.14684` tags speech/environment separation. (b) `self-supervised-speech`: WavLM features of each isolated source are the distillation target for each stream's semantic tokens, the token space the LLM generates; the codec's encoder is Qwen3-Omni's. Recommendation: keep both. |
| `2612.26159` | concept_scope, task, citation | LIVoice-Simul. (a) `evaluation-metrics` on GAP without human validation, on the methodology finding that first-audio latency and playback continuity diverge. (b) Page `task: [SCA, evaluation]` (FluentS2STBench is one of three stated contributions). (c) LLaMA-Omni 2 linked as `2025.acl-long.912` because the paper cites the ACL version; follows whatever the pending LLaMA-Omni2 duplicate decision settles. Recommendation: keep (a) and (b); (c) revisit with the duplicate decision. |
| `2612.28729` | related_concepts, vocabulary | Duplex-Qwen3-4B. `spoken-language-model` as the closest existing slug (LLM adapted for full-duplex turn-taking, positioned against Moshi, SyncLLM, LSLM), although it reads text tokens rather than speech, so it misses the slug's standing rule. Belongs to the `turn-taking` gate candidate (BACKLOG). Recommendation: keep until the gate. |
| `2612.29967` | concept_scope | PromptDub. `evaluation-metrics` rests on a methodology finding (EmoSim stays between 0.87 and 0.90 across variants while emotion DTW ranges from 15.75 to 34.07), not on validation of the DTW metric against human judgments. Recommendation: keep (methodology-finding precedent). |
| `2612.33294` | organization, concept_scope | PATHOS-TTS. (a) Organization "Tencent / Zhejiang University" rests on email domains only (no institution is named anywhere in the paper). (b) `zero-shot-tts` rests on the paper's statement that ESD test speakers are held out; the split is not detailed. Recommendation: keep both. |
| `2612.34401` | concept_scope | Uzbek VITS telephony. `streaming-tts` excluded: phrases are emitted as each finishes and time to first audio is measured with the cache disabled, but nothing streams within an utterance and chunked decoding is future work. Single slug `gan-vocoder`. Recommendation: keep excluded. |
| `2612.30247` | field_significance | COMUS. First single-model multi-talker conversational S2ST with listener-validated gains could read as `high`; rated `moderate` because SODA-SoulX speech data will not be released and the system trails a same-backbone text-output system on objective translation for long conversations. Recommendation: keep `moderate`. |
| `2612.36528` | concept_scope | CueDuet. `emotion-synthesis`: the speech stream is trained and evaluated (VES, listening test) on emotion-appropriate delivery, but style is inferred from reply text with no explicit emotion conditioning. Precedent: empathetic-dialogue pages FreezeEmpath `2604.18159`, ParaS2S `iclr-2026-CcmDDh070o` and OpenS2S `2025.emnlp-demos.70` carry it. Recommendation: keep. |
| `2612.37696` | concept_scope | LAST. `disentanglement`: the reflect-and-recover loop is an explicit objective ablated against plain reconstruction (and over rotation angles) that lowers source-speaker similarity through content features, but the paper frames it as speaker transformation, not representation separation. Recommendation: keep (ablated objective mechanism, per the 2026-12-21 rule). |
| `2612.38581` | concept_scope, field_significance | ExpCritic. (a) `spoken-language-model`: the judge is a LoRA-adapted audio LLM consuming speech, but it scores rather than converses; parent SpeechJudge `iclr-2026-I9ED9VWZq6` carries the slug. (b) `autoregressive-codec-tts`: GRPO LoRA goes on "the actor's attention and feed-forward projections" with a reward on generated codec-token length; the paper never names the AR LM. (c) `moderate` vs `high` (released human-validated reward model with listener-confirmed RL gains; recipe follows SpeechJudge). Recommendation: keep all three. |
| `2612.38633` | concept_scope, field_significance | VOX. (a) `autoregressive-codec-tts` on a raw-waveform AR model by the continuous-output precedent (DiTAR, CLEAR); belongs to the continuous-latent AR gate candidate. (b) `streaming-tts`: the paper frames chunk-wise KV-cached emission as "causal streaming" and measures first-chunk TTFB, but the default 32-NFE setting is slower than real time (RTF 1.593; 16 NFE gives 0.912). (c) `moderate` vs `high` (first pretrained-LLM AR raw-waveform TTS, but quality trails NAR baselines). Recommendation: keep all three. |
| `2612.38755` | concept_scope | LeanTTS. Main session removed `autoregressive-codec-tts`: generation is chunk-causal over continuous latents (each chunk conditioned on earlier generated ones), but it is one flow-matching model with no LM backbone, like CaDiS `2611.38447`, which does not carry the slug. Added to the continuous-latent AR gate candidate. Recommendation: keep removed until the gate decides. |
| `2612.39974` | concept_scope, field_significance | SpeechReader. (a) `spoken-language-model` excluded: a frozen text LLM reads SpectroText rather than consuming speech through an adapted model, though it answers MMAU speech questions and edits real recordings. (b) `gan-vocoder` (and `GAN` in architecture) applied because BigVGAN-v2 is fine-tuned 40k steps with its GAN losses on decoder outputs; inherited component. (c) `high` vs `moderate`: new paradigm, but generation quality is well below dedicated TTS. Recommendation: keep (a) and (b); (c) your call. |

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
    if '2026-10-01' <= str(m.get('published_date') or '') <= '2026-12-31':
        c[m['status']] += 1
print(f\"Ingested: {c['ingested']} | Remaining: {c['accepted']} | Rejected: {c['rejected']}\")
"
```

---

## Commit / Push Workflow

See `docs/ingest-protocol.md` (section 9, Session close) for the commit, push, merge and
site-bump sequence and the worktree notes.
