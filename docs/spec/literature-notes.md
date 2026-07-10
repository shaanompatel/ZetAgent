# Spec — Literature notes

One file per ingested document: `kasten/literature/<doc-slug>.md`, where `<doc-slug>` matches
the corpus filename minus extension. Literature notes are the agent's **engaged reading** of the
document — a mix of faithful, source-anchored capture and the reader's own marked thinking. The
faithful captures are the first link of the provenance chain; the zettel creation pass later
uses the literature notes as a resource for creating zettels (zettel creation may still also
re-enter the source) - see [ingestion.md](ingestion.md) for more details on the full 
reading-to-zettels workflow. 

## 1. Active reading, not transcription

Literature notes are what an engaged reader writes while reading: the important and interesting
ideas, plus their own reactions to them — comments, questions, predictions, connections. They
are **not** a bulleted rewrite of the source into atomic fragments. A literature layer that
merely restates every sentence of the document is high-effort and low-value: it adds nothing a
re-read of the source wouldn't, and it buries the few ideas that matter under transcription. The
failure mode this section exists to prevent is exactly that — notes that "do nothing more than
rewrite the source document into atomic, bulleted form."

Two kinds of line, always visibly distinct:

- **Source notes — what the document says.** Faithful restatements of the document's actual
  content (findings, definitions, mechanisms, design choices, results, caveats), in the agent's
  own words, each carrying a page/section anchor and a block ID. These are the non-negotiable
  truths drawn straight from the text, and they are the provenance anchors zettels cite.
  *Faithful, not interpretive:* a source note records what the document claims, never what the
  agent makes of it (that goes in a reader note).
- **Reader notes — what you think about it.** The agent's own voice while reading: a comment, a
  question the text raises, a prediction about where it is going, a connection to something
  elsewhere. Written as a `> <tag>:` blockquote aside (§2) so it can **never** be mistaken for
  the document's own claim. This is where critical engagement lives — and it is where many of the
  richest zettels (inference, tension, connection) later come from. Reader notes are encouraged,
  not incidental; a reading that produced none is a reading that didn't think.

**Coverage, not exhaustiveness.** Cover the document's substance — the important ideas across the
*whole* document, not just the opening pages or the exciting parts. But coverage means *not
missing what matters*, not *transcribing everything*: skip the obvious and the incidental,
capture what an engaged reader would actually note and react to. Because the zettel creation phase 
may re-enter the source ([ingestion.md](ingestion.md)), a missed idea is recoverable — so the notes do 
**not** have to be exhaustive to protect downstream work; they have to be *thoughtful*. (Selection of what
becomes a *zettel* is a later task — but this pass is already a reading mind at work, not a
scanner.)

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

Notes follow the document, grouped by region. **Source notes** (plain bullets) restate what the
document says and carry a page/section anchor + block ID. **Reader notes** (`> <tag>:` blockquote
asides) are the agent's own thinking and carry a block ID; an anchor only when a span prompted them.

## §3.2 Attention (p.4–5)

- An attention output is a weighted sum of values, weighted by query–key compatibility. (p.4, §3.2) ^aiayn-23
- Scaled dot-product attention divides scores by √d_k to counter softmax saturation at large d_k. (p.4, §3.2.1) ^aiayn-24
  > question: Why √d_k specifically and not a learned temperature? The variance argument fixes the scale, not whether dot-product is the right similarity at all. ^aiayn-25
  > connection: Same shape as associative-memory lookup — this is content-addressing. Likely a zettel. ^aiayn-26
- > prediction: If d_k is a bottleneck, later work will swap the similarity function. (confirmed below, ablation row B) ^aiayn-27
```

**Reader-note tags** are a small open set — `comment`, `question`, `prediction`, `connection`
(plus `agent inference` when you draw a conclusion the source does not state). Not a rigid
taxonomy; the point is that the aside is visibly *yours*, not the document's.

## 3. Anchors and block IDs

- **Anchor format:** `(p.<page>, §<section>)` — page mandatory on **source notes**, section when
  available. The anchor must point at a span that genuinely supports the note — an authoring
  discipline. (The validity script checks the anchor and block ID are *present* and that
  block-refs *resolve*; whether the span actually supports the note is verified by inspection.)
  One anchor may serve several notes when a dense span supports multiple ideas.
  **Reader notes** carry an anchor only when a specific span prompted them; a prediction or a
  cross-document connection often has no single supporting span, and that is correct. The test
  is *aboutness, not proximity*: anchor when the thought is **about** one identifiable span — it
  questions, qualifies, or reacts to that particular claim and would lose its meaning detached
  from it. Omit the anchor when a span merely *triggered* a thought that then ranges beyond it
  (a generalization, a cross-paper connection, a prediction about later sections). *Borderline
  example:* reading "LTI parameters are constant across time," a `> question:` asking *"does this
  specific constancy claim hold under the discretization in eq. 4?"* is about that span → anchor
  it; a `> connection:` noting *"this whole time-invariance framing parallels how CNNs share
  kernels across position"* was triggered there but is a claim about two architectures → no
  anchor. When genuinely unsure, prefer anchoring (the block ID is mandatory either way; a
  too-eager anchor is a smaller fault than a lost provenance trail).
- **Block IDs:** `^<docabbrev>-<seq>` (e.g. `^aiayn-07`), on **both** kinds of note, stable
  forever — zettels link to them (a zettel may cite a reader-note block when it elevates an
  inference recorded during reading). Assigned in **creation order**: a note added in a later
  reading pass takes the next unused number, so IDs may read non-monotonically against document
  order. That is correct; **never renumber** (renumbering breaks inbound zettel links).
- **One physical line per note.** Unlike a zettel's `## Links` justifications (which may
  soft-wrap across lines), a source or reader note here — anchor and block ID included — must sit
  on a single physical line. The validity script checks each line independently and won't see an
  anchor or block ID that wrapped onto a continuation line. Keep individual notes short rather
  than wrapping them.

## 4. Quotes

Allowed **here only**, sparingly, as markdown blockquotes — and only when the exact wording
itself matters (a definition, a coined term, a precisely-hedged claim). A quote is a kind of
source note (it reports the document verbatim); it is never a substitute for restating in the
agent's words, and is distinct from a `> <tag>:` reader aside, which is the agent's own voice.
Quotes never appear in zettels or structure notes.
