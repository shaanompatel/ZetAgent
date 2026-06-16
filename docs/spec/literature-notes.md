# Spec — Literature notes

One file per ingested document: `kasten/literature/<doc-slug>.md`, where `<doc-slug>` matches
the corpus filename minus extension. Literature notes are the faithful, source-anchored layer
(Ahrens' "literature notes"); they are the first link of the provenance chain and the raw
material pass 2 distills from.

## 1. Extraction is high-recall, not selective

The defining discipline of this layer is **coverage**. Pass 1 captures *every distinct idea
the document contains that could plausibly matter later* — findings, definitions,
argument-steps, design choices, motivations, caveats, results, even asides — at fine
granularity. Selection (what deserves a zettel) is pass 2's job and must not be pre-empted
here; under-extracting in pass 1 silently caps everything downstream, because a zettel can
only distill an idea that was captured.

Practical bar:

- **One note per distinct idea, not per section.** A paragraph often holds several ideas; a
  section often holds a dozen. If a literature note bundles two ideas, split it.
- **Over-capture is cheap and correct.** Notes that turn out to matter to nothing show up only
  as un-cited blocks — harmless. Ideas never captured are invisible losses. Bias toward more.
- A document of substance yields *many* literature notes. If a multi-page paper produced only
  a couple dozen, suspect under-extraction and re-read (see [ingestion.md](ingestion.md)
  multi-pass reading).
- **Faithful, not interpretive.** Record what the document says, including what seems
  unimportant. Distillation judgment, synthesis, and inference are deferred entirely to pass 2.

## 2. File format

```markdown
---
type: literature
source-file: corpus/attention-is-all-you-need.pdf
title: "Attention Is All You Need"
authors: [Vaswani, Shazeer, Parmar, "..."]
year: 2017
ingested: 2026-06-12
status: pass1            # pass1 → distilled (set after pass 2 completes for this doc)
---

# Attention Is All You Need — literature notes

Notes appear in document order. Each is atomic-ish, faithful, and carries (a) a page/section
anchor and (b) an Obsidian block ID for inbound links from zettels.

- Recurrent models compute h_t from h_{t−1} and input t, so a training example is processed
  position by position — inherently sequential. (p.2, §1) ^aiayn-03
- Scaled dot-product attention divides scores by √d_k to counter softmax saturation at large
  d_k. (p.4, §3.2.1) ^aiayn-11
- > "exact quote, only when the wording itself matters" (p.5, §3.3) ^aiayn-xx
```

## 3. Anchors and block IDs

- **Anchor format:** `(p.<page>, §<section>)` — page mandatory, section when available. The
  anchor must point at a span that genuinely supports the note — an authoring discipline. (The
  validity script checks the anchor and block ID are *present* and that block-refs *resolve*;
  whether the span actually supports the note is verified by inspection — Decision #12.) One
  anchor may serve several notes when a dense span supports multiple ideas; that is expected,
  not a defect.
- **Block IDs:** `^<docabbrev>-<seq>` (e.g. `^aiayn-07`), stable forever — zettels link to
  them. Assigned in **creation order**: a note added in a later reading pass takes the next
  unused number, so IDs may read non-monotonically against document order. That is correct;
  **never renumber** (renumbering breaks inbound zettel links).

## 4. Quotes

Allowed **here only**, sparingly, as markdown blockquotes — and only when the exact wording
itself matters (a definition, a coined term, a precisely-hedged claim). Never as a substitute
for restating in the agent's words. Quotes never appear in zettels, structure notes, or the brain.
