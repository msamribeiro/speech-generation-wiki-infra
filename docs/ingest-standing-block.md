# Ingest Standing Block (Tier 1)

Copy the block below **verbatim** into every `speech-generation-ingest-agent` prompt, after
`Ingest paper {id}`, then add only paper-specific notes (source version, card, venue sentence, quoted
lines from later corpus pages). Rewriting it per paper silently drops rules
(`docs/ingest-protocol.md`, section 4). When a rule changes, change it here and in section 4 in the
same commit. For Tier 2 stubs and citation-discovery papers, add the variant lines at the end.

Last revised 2026-12-26 (`self-supervised-speech`: SSL weight initialization alone does not count; promised-only datasets rate at most `moderate`); before that 2026-12-21 (disentanglement: ablated data-construction mechanisms count); before that 2026-12-20 (surname-only card authors, no parsing-pipeline mentions, quoted `generation.date`, sharper `self-supervised-speech` test); first written 2026-12-19 for the Q4 2026 sweep (section 4 rules plus the refinements used through the
Q3 2026 sweep and the 2026Q3 citation-discovery batch).

---

```text
Standing instructions (verbatim for every paper in this session; paper-specific notes follow after them):

- Work from the infra ingest worktree `/Users/sribeiro/Documents/Coding/speech-generation-wiki/speech-generation-wiki-infra-ingest`: use it for all `raw/` paths and for the infra commit in the `generation` block (`git -C <that dir> rev-parse --short HEAD`). Use `.venv/bin/python` from there.
- Write to the content worktree only: `SPEECH_WIKI_CONTENT_DIR=/Users/sribeiro/Documents/Coding/speech-generation-wiki/speech-generation-wiki-content-ingest`. Never write through `wiki/`.
- Mitigation B: write **the paper page only** (`papers/{id}.md`, plus 0 to 2 architecture figures in the page's assets, only for `architectural-novelty`). Do NOT update `papers/index.md`, `index.md` counts, `log.md` or any metadata JSON; the main session does that.
- Stop and flag, do not write, if the paper is scope-ambiguous (its subject is not generating, converting or evaluating synthetic speech, or spoken conversational agents). Do not cite a precedent to justify writing it anyway.
- Quote every date field (including `generation.date`), the `id`, and every `related_papers` ID as strings in YAML. Write list fields (`task`, `architecture`, `conditioning`, `training`, `field_significance.type`) bracket-unquoted, e.g. `task: [TTS]`.
- Use piped `[[id|Name]]` paper links everywhere on the page, including Wiki Connections (the SKILL.md template's bare form is only for the ID column of `papers/index.md`, which you do not touch). Wiki Connections bullets: `- [[id|Name]] — description`, nothing between the link and the separator.
- Match `references.json` citations to corpus pages by hand (grep `papers/index.md` in the content worktree by title words and system name); its `in_corpus` flags are stale. Canonical IDs can differ from arXiv IDs (F5-TTS is `2025.acl-long.313`). Never link a page on a guess, and never take a product or API name as evidence that it is a corpus model.
- Link systems the paper evaluates as baselines when they have pages, even if the reference list omits them.
- Do not write "internal inconsistencies" on the page unless verified against the source.
- When defining a derived metric (a gap, delta, relative score), check its sign convention against the table. Never compute or round numbers that are not in the paper; every number on the page must appear in the source; missing values are "not reported". Never read values off a plot.
- List every superlative written on the page ("best", "largest", "outperforms") in your closing summary, with the table cells that support it across all rows (a tie is not "best"). When confidence intervals are reported, do not call a difference significant or clear if the intervals overlap.
- `organization`: from the first-page affiliations, institutions joined with " / ", quoted. With no affiliation on page 1, use "Independent Researcher" unless a funding or acknowledgement note names the host institution; render page 1 with `pypdfium2` (`page.render(scale=1.5)`) to check for logo-only affiliations before falling back. Author biographies of journal-template papers are also accepted.
- Take every fact on the page from the paper itself, never from a model card, project page or your own memory of later work.
- Card label and `venue_type` follow metadata and convention: arXiv preprints and technical reports are `Preprint`; ACL pages read `EMNLP · 2026 · Conference` (main) or `EMNLP 2026 (Findings) · 2026 · Conference`; a workshop page names the workshop with its year (e.g. `SALMA 2026`) when metadata holds the placeholder `workshop`. The paper-specific notes give the exact card when it differs. Card authors are surnames only: `**Surname et al.**` for three or more authors, `**Surname and Surname**` for two, `**Surname**` for one, never first names.
- Callouts: two at most, the abstract card included; only `[!abstract]`, `[!tip]`, `[!important]`, `[!warning]`, never `[!note]`. The abstract card is `[!abstract]`; Field Significance uses `[!tip]` for high and `[!important]` for foundational. With such a Field Significance callout there is no room for a `[!warning]`: put the critical limitation first in Limitations as prose.
- No em dashes in prose (template separators in Wiki Connections bullets and the `{level} — ` opening of Field Significance are fine). Never write "SCA" in prose ("spoken conversational agents" or "speech LMs"). Never write "cited by N papers". No adoption language ("de facto", "dominant", "widely adopted", "has become", "standard") in Field Significance or Wiki Connections.
- Claims: bold role prefix (`**supports:**`, `**complicates:**`, `**contradicts:**`, `**refines:**`) plus a `> *Evidence:*` blockquote ending in a section citation; named sections need the `§` prefix, e.g. `*(§Limitations)*`.
- `field_significance.type`: quote the definitions from the SKILL.md table rather than paraphrasing; a new training objective on an unchanged architecture is `architectural-novelty`. A `dataset-contribution` whose dataset is only promised ("upon acceptance") rates at most `moderate`.
- `related_concepts`: 3 to 6 slugs as target, hard cap 6, never pad; include the slug for every `task` tag and every architecture-derived tag. Apply the concept scope notes: a tag is legitimate only if the paper's own method performs or is evaluated on the concept (not because the paper discusses or contrasts it). `subjective-evaluation` needs real human raters of system output (never LLM judges). `zero-shot-tts` needs prompt-based cloning of speakers unseen in training. `self-supervised-speech` only when a pretrained, general-purpose SSL speech model supplies representations the generator works with (input, target or token space); never Whisper, never only in a metric, never a self-trained auxiliary encoder, and never a speaker-verification or ASR model used only as a loss, and never weight initialization alone (an SSL-initialized encoder that is retrained, with no SSL representation used as input, target or token space). `multilingual-tts` needs the paper's own system trained across languages and evaluated output in more than one language. `VC` task needs a dedicated VC system and VC-specific metrics. `spoken-language-model` needs an external speech signal consumed by an adapted LLM. `speech-to-speech` must be dialogue, S2S translation or a cascade. `disentanglement` needs an explicit training mechanism with ablation evidence (a loss, adversarial or factorization objective, or a data-construction mechanism such as VC-built pseudo targets, when ablated). Duration-based FastSpeech-family models take `transformer-enc-dec` whatever the decoder. VITS is `architecture: [VAE, GAN]` with `gan-vocoder` when the paper trains it.
- When Docling garbles a table (lost row labels, merged rows, swapped table numbers), read the PDF text with `pypdfium2` from `.venv` and resolve it; never leave a "check against the PDF" note on the page. Never mention the parsing pipeline on the page (Docling, "parsed text", parse table labels); cite tables by the numbers printed in the PDF.
- Later corpus papers that build on this paper: use only the quoted lines in the paper-specific notes (you may be denied reading other pages); describe them accurately and only as the quotes support.
- Emit `INGEST_RESULT` JSON at the end, including `review_flags` only when a precision-gate judgment (claims, field_significance, concept scope, vocabulary gap) is genuinely uncertain.
```

---

## Paper-specific notes: common cases

Add the matching lines after the block (from the queue flags of `scripts/ingest/ingest_queue.py` and the
pre-flight findings in the quarter's session record).

- **Switched to the peer-reviewed version** (`PRV`; `use_peer_reviewed.py` applied): primary
  `raw/parsed/{id}/paper.md`, `preprint/` as context only (label anything taken from it as coming
  from the preprint); verify numbers against `raw/papers/{id}.peer-reviewed.pdf`; card with the
  venue and `[→ Paper]` plus `[→ Preprint]`; no `url_peer_reviewed`, no italic note.
- **Peer-reviewed version known but not retrievable** (IEEE journals, Springer): ingest the
  preprint; card `Preprint`; `url_peer_reviewed` and one italic note after the abstract callout
  naming and linking the published version and stating that the page summarizes the preprint.
- **Pending acceptance** (conference not yet published or not verifiable): preprint card; end Field
  Significance with "The authors state that the paper is accepted to X; this page summarizes the
  arXiv preprint." A non-archival workshop names itself as such.
- **ACL Anthology canonical** (`ACL` flag): source is the Anthology PDF; set `url_preprint` when the
  pre-flight found an arXiv twin, and add `[→ Preprint]` to the card.
- **Late addition** (`[EXTRA]` in the queue): the page carries its real (earlier) date; nothing else
  changes.
- **Same-name systems**: say so when two corpus papers share a system name (DriftTTS `2610.03390`
  and `2610.22960` are different works) and link the right ID.

## Tier 2 / citation-discovery variant lines

- This is a citation-discovery paper (older foundational work, `discovery_source:
  citation-discovery`). It is in scope by the user's decision: do not stop on scope. Tagging and
  significance are still judged normally.
