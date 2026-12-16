# Citation Discovery

One of the most reliable signals for finding missing papers is the corpus itself. Every paper we ingest includes a reference list, and collectively those lists form a citation graph — a map of what the field is actually reading and building on. Papers cited by many corpus papers, but not yet in the corpus themselves, are strong candidates for ingestion. This document describes how we build and maintain that graph.

---

## How the index is built

Every parsed paper produces a `references.json` file (written by the Docling pipeline) containing structured reference entries. Each entry may carry a title, an arXiv ID, a DOI, a publication year, and a raw bibliography string. The `citation_index.py` script scans all of these files and aggregates them into a single index.

For each out-of-corpus reference, the script assigns a canonical key using a priority chain:

```
arxiv:{id}  >  doi:{doi}  >  title:{normalized_title}  >  raw:{raw_prefix}
```

This means that if two corpus papers both cite arXiv:2308.16692, they contribute to the same entry. If a paper is cited by title only (no arXiv ID or DOI), the key falls back to a normalized form of the title — lowercase, alphanumeric only, truncated to 120 characters. The `cited_by` list accumulates the IDs of every corpus paper that references the entry, and `citation_count` is its length.

The output is `raw/citation_index.json` — a sorted list of all out-of-corpus references, with each entry including its citation count, the papers that cite it, a `speech_relevant` flag (based on the same keyword filter used for fetching), and whatever structured metadata was available.

---

## The deduplication problem

In practice, the same paper frequently appears under multiple keys. A bibliography entry in one paper might carry the arXiv ID; a bibliography entry in another paper for the exact same work might cite it by title only, or use a slightly different title form. These end up as separate entries in a naive implementation.

When we first analysed the index (built from 176 parsed papers), the problem was already visible at the top of the list:

| Paper | Entries | Combined count |
|-------|---------|---------------|
| Whisper | `arxiv:2212.04356` (53×) + `title:robustspeech...` (143×) | 196× |
| UTMOS | `arxiv:2204.02152` (83×) + `title:utmosutokyo...` (80×) | 163× |
| LibriTTS | `arxiv:1904.02882` (81×) + `title:libritts...` (68×) + `doi:...` (8×) | 157× |
| HiFi-GAN | `arxiv:2010.05646` (17×) + `title:hifigan...` (105×) | 122× |
| EnCodec | `arxiv:2210.13438` (117×) + `title:highfidelity...` (62×) | 179× |

The root cause: the key is locked in on first encounter. If the first corpus paper to cite Whisper does so with an arXiv ID, the entry is stored under `arxiv:2212.04356`. If another paper cites the same work without an arXiv ID but with the full title, the script sees a new key — `title:robustspeechrecognitionvialargescaleweaksupervision` — and creates a second entry. The two entries accumulate citations independently and neither is aware of the other.

The inline upgrade logic (which already patches in a missing `arxiv_id` when a later sighting of the same key provides one) cannot fix this because the sightings are under different keys and never meet.

---

## The fix: a two-pass approach

### Pass 1 — deterministic title merge

After the full collection pass, the script runs a second pass over all entries grouped by normalized title. Any group with two or more entries is collapsed: the most canonical key wins (same `arxiv: > doi: > title: > raw:` priority), and the `cited_by` sets from all others are unioned into it. If the canonical entry gains an `arxiv_id` through this merge and was stored under a `title:` key, it is re-keyed to `arxiv:{id}`.

This pass is exact — no approximation — and handles every case where the title strings are the same modulo case and punctuation. On the full corpus (875 parsed papers), it collapsed 570 duplicate groups and merged away 602 entries.

### Pass 2 — fuzzy candidate detection

After the deterministic merge, the script computes token Jaccard similarity between titled entries with at least 5 citations. Pairs scoring ≥ 0.85 with different normalized titles are written to a `merge_candidates` field in the output JSON. These are not merged automatically — a high Jaccard score can just as easily indicate genuinely distinct papers (a model family sharing a title template, for example) as a real duplicate.

On the current corpus, 5 candidate pairs were surfaced. All were confirmed as distinct papers — different models in the Qwen and Step-Audio families, and DNSMOS vs DNSMOS P.835 (a later publication, not a variant citation). The fuzzy pass is a human-review aid, not an automatic merge.

### Manual overrides

Some duplicates are neither caught by exact title normalization nor well-described by Jaccard similarity: a reference where the word "large" was dropped from the title in some citations (SpeechTokenizer), or a dataset cited under six different version strings and DOIs (CSTR VCTK). These are handled by `raw/citation_merge_overrides.json`, a small JSON file where each entry specifies a canonical key and the keys to merge into it. The script applies this file as a third pass, after both the deterministic and fuzzy stages. Adding a new override requires editing that file and re-running the script.

---

## What the index enables

With deduplication fixed and the prefilter removed, the index is a usable starting point for two things:

**Citation discovery.** The Citation Discovery Workflow (governed by AGENTS.md) surfaces out-of-corpus papers cited by three or more corpus papers. The top of the list is predictably the foundational papers — Whisper, VALL-E, HiFi-GAN, WaveNet, VITS — but the middle tiers reveal papers we haven't yet ingested that the community is consistently building on. Running discovery after each major ingest batch keeps the corpus from drifting away from what the field actually cites.

**Quantitative analysis.** Citation counts give a rough signal of a paper's influence within our corpus. This isn't the same as real-world influence (our corpus has biases, papers can be cited negatively, recent papers haven't had time to accumulate citations), but as an internal consistency check — which papers does the field keep returning to? — it's useful. The counts are also a reasonable input for prioritizing Opus quality passes: a paper cited 80× by corpus papers is a stronger candidate for a detailed rewrite than one cited twice.

---

## Quarter-close refresh

Citation discovery runs at the close of every quarter's ingestion, before that quarter is
integrated, so the corpus keeps up with what the quarter's papers cite. The 2025Q3–2026Q2 lists were
first produced by hand on 2026-06-07 and rebuilt with the script below on 2026-11-22.

1. **Rebuild the index** from the current parse: `python scripts/discover/citation_index.py`.
   Review any new fuzzy candidates; add confirmed duplicates to
   `raw/citation_merge_overrides.json` and rebuild.
2. **Count the closing quarter:**
   `python scripts/discover/citation_quarterly_top.py --quarters 2026Q3 --top-n 100
   --compare {previous run}.json --output docs/records/{date}-discovery-quarterly-top100-{quarter}`.
   Citing papers are active, non-duplicate records published in the quarter (canonical
   `published_date`), excluding earlier citation-discovery records. Every reference is resolved
   through the deduplicated index, and each candidate is checked against current metadata
   (arXiv ID, DOI, normalized title, preferring an active record), because the parse-time
   `in_corpus` flags go stale once a cited paper is ingested.
3. **Review the candidates that are not in the corpus** with the user and assign tiers using the
   June rules (`docs/records/2026-06-09-cd-ingest-strategy.md`): Tier 1 full pages for TTS/VC
   systems, codecs, spoken conversational agents, speech-relevant evaluation and datasets,
   self-supervised speech models (user, 2026-11-22) and methods central to TTS; Tier 2 stubs for
   general ML, ASR, general datasets, metrics and tools.
4. **Onboard:** write a manifest in `docs/records/` and run
   `python scripts/fetch/citation_discovery_fetch.py --manifest {manifest}`, then set
   `ingest_tier` and `corpus_role`. Papers without an arXiv version get hand-built metadata from
   Crossref, DataCite or the publisher (`needs_manual_pdf` when no PDF is retrievable). Download,
   parse, and ingest Tier 1 pages and Tier 2 stubs; log a `discover` line in `raw/pipeline_log.md`.

The 2026-06-07 run computed per-quarter counts without resolving title-only citations, so papers
cited mostly by title (WavLM, HuBERT, SoundStream, DAC, VITS) never reached the per-quarter top 100.
The 2026Q3 refresh (2026-12-16) found only 7, since the November run had added most of the classics:
Glow-TTS, StyleTTS 2, InstructTTS, kNN-VC and MMS (Tier 1), DNSMOS P.835 and SUPERB (Tier 2).
`citation_discovery_fetch.py` now reads the quarter columns from the manifest header and takes
`--tier ID=N` and `--role ID=ROLE`, so tiers and roles no longer need setting by hand.
The 2026-11-22 refresh found 40 such papers not in the corpus and onboarded all of them
(`docs/records/2026-11-22-discovery-quarterly-top100-2025Q3-2026Q2.md`).

---

## Current state

The index was last rebuilt on 2026-06-07 from 894 parsed papers (875 in-corpus + some reference-only). Summary:

| Metric | Value |
|--------|-------|
| Total out-of-corpus reference sightings | 36,460 |
| Unique entries (before dedup) | 17,084 |
| Merge groups collapsed | 570 |
| Manual overrides applied | 6 |
| Unique entries (after dedup) | 16,476 |
| Speech-relevant (keyword-filtered) | 1,569 |
| Fuzzy candidates remaining | 5 (all confirmed distinct) |

Top cited out-of-corpus papers (post-dedup):

| Count | Paper |
|-------|-------|
| 208× | Moshi (Défossez et al., 2024) |
| 196× | Whisper (Radford et al., 2022) |
| 179× | EnCodec (Défossez et al., 2022) |
| 163× | UTMOS (Saeki et al., 2022) |
| 157× | LibriTTS (Zen et al., 2019) |
| 123× | HiFi-GAN (Kong et al., 2020) |
| 121× | WavLM (Chen et al., 2021) |
| 107× | HuBERT (Hsu et al., 2021) |
| 107× | VALL-E (Wang et al., 2023) |
| 104× | SpeechTokenizer (Zhang et al., 2023) |

---

## Known limitations

**~11,000 entries have no extractable title.** These are stored under `raw:` keys derived from a normalized prefix of the bibliography string. They cannot be deduplicated against each other or against titled entries. Many are one-off citations of minor works; some are repeated citations where Docling couldn't extract a structured title. The raw string is preserved in `raw_sample` and is readable, but matching across `raw:` entries is not currently attempted.

**The index reflects a bounded slice of the literature, not the field universally.** Parse coverage is complete for all fetched papers — the limitation is at the fetch level. We cover arXiv cs.SD/eess.AS/cs.CL, Interspeech 2025, ACL/EMNLP/NAACL 2025, ICLR and NeurIPS 2025–2026, with consistent venue coverage across the July 2025–May 2026 window. Papers from ICASSP, ASRU, SLT, ICML, and older conference years never appear as citors, so their citation behaviour doesn't influence the counts.

This bounded scope is a constraint on generalisability, but it also makes the index useful in a way that a universal citation count would not be. The question it answers precisely is: *within this slice of the TTS/VC/SCA literature, during this period, which papers was the community most consistently building on?* That's a well-defined and answerable question. A paper with 196 citations in our index was cited in roughly 22% of all corpus papers published between July 2025 and May 2026 — a concrete statement about the field during that window.

Because venue coverage is consistent across the window, the index also supports trend analysis across time slices. Rebuilding the index quarterly and comparing the top-cited lists would show whether foundational papers like VALL-E and HiFi-GAN are holding their position or being displaced by newer work, whether evaluation papers are being cited more or less as the field matures, and which new papers are rising fastest in community uptake. That kind of longitudinal view — "top 100 cited papers, TTS/VC literature, 2025 H2 vs 2026 H1" — is exactly what a corpus with consistent fetch methodology enables.
