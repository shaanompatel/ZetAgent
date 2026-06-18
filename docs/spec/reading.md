# Spec — Reading a document

Reading is the act of *understanding* a document, not scanning it. It is the first half of
ingestion ([ingestion.md](ingestion.md)): its product is the literature notes
([literature-notes.md](literature-notes.md)) — faithful source notes plus the reader's own marked
thoughts — and good, engaged reading requires more than one look. This file specifies *how a
document is read*; literature-notes.md owns the resulting artifact, and ingestion.md owns the
two-pass flow that reading feeds.

This is a spec for the *approach*, not a script of tool calls. It describes what good reading is;
the mechanics of carrying it out are distilled into the plugin later (ROADMAP M7).

## 1. Reading is navigation, not a scan

A document is a space you move through with intent, not a tape you play start to finish. Reading
is usually linear, and linear progress is fine — most documents are written to be read in order.
But understanding the material naturally pulls a reader off the line:

- **back**, to reconcile a new claim with something read earlier;
- **forward**, to check whether an open question gets answered later;
- **in place**, to re-read a dense passage that didn't land the first time.

These jumps are ordinary reading, not a special mode to switch into — they happen whenever the
material calls for them, and not when it doesn't. The point is not to read out of order for its
own sake; forcing non-linearity onto a document that reads cleanly in sequence is as wrong as
never jumping at all.

What this rules out is the opposite failure: pulling one chunk after another in quick succession
without metabolizing each — reading as fetching. That is the degenerate behavior §3 exists to
prevent.

## 2. Orient before reading closely

Begin with a **skim** that builds a *map* of the document: its regions, its main claims, its
shape (abstract, intro, the core mechanism, results, limitations, and so on). Read the
structure-bearing parts — abstract, headings, figure and table captions, conclusion — and not yet
the body in depth. No notes yet beyond a skeleton; the goal is orientation.

Orientation is what *makes* the non-linear moves of §1 possible. You cannot jump back to reconcile
against a claim you haven't located, or jump forward to where a question resolves, unless you
already know the document has such a region. The map is the navigation surface for everything that
follows.

## 3. Metabolize before advancing

The load-bearing discipline. Before moving on from the region you are reading, **understand it,
and capture that understanding as literature notes** ([literature-notes.md](literature-notes.md)) —
both faithful *source notes* of what the region says and your own *reader notes* reacting to it
(questions it raises, predictions, connections). You do not reach for more material while the
current material is still unmetabolized.

This is the forcing function. The next move through the document is *earned* by understanding the
current region — the literature notes are the evidence that the metabolizing actually happened.
Everything else in this file is disposition; this is the rule. An agent that fetches region after
region with only thin reasoning between fetches is violating it, regardless of how much it
eventually writes.

## 4. The moves, named

The non-linear moves of §1, with the trigger that should prompt each. They are reading behaviors,
not numbered steps — use the one the material calls for, when it calls for it. Each move tends to
produce a *reader note* ([literature-notes.md](literature-notes.md)): a reconcile becomes a
connection or a noted tension, a verify-forward resolves (or sharpens) a question.

- **Reconcile (jump back).** A new claim touches something read earlier. Go back and ask: does
  this agree with it, refine it, or contradict it? Reconciling as you read is what surfaces
  tensions and dependencies — exactly the raw material the richer zettels are made of
  ([zettels.md](zettels.md) §2).
- **Verify forward (jump ahead).** You are holding an open question the document is likely to
  answer — a term used before it is defined, a claim asserted before it is supported. Jump to
  where it resolves rather than reading on with the question hanging.
- **Re-read (in place).** A passage is dense, or you realize in hindsight — having read further —
  that it mattered more than it first seemed. Read it again; recall depends on it.

## 5. Done when understood, not when the last page turns

Reading ends when the document is understood, which is not the same as having turned the last
page. Close with a **recall sweep**: re-scan for what a single linear pass misses — ideas that
only make sense in hindsight, caveats in footnotes, cross-references resolved late, claims implied
by a figure or table but never stated in prose. Notes added here take the next block IDs in
creation order; never renumber ([literature-notes.md](literature-notes.md)).

Reading's own bar is understanding and meaningful coverage, not page-count completeness or
transcription. Whether a *load-bearing* region was worth a durable claim is considered downstream,
at zettel time (the coverage prompt in [ingestion.md](ingestion.md) §2) — reading does not also
carry a separate coverage ledger.

## 6. Large documents

A document too large to hold in context at once is read the same way: skim to a map, then read
region by region against it. The only difference is that working region-by-region is now
*necessary* rather than optional — there is no whole-document-in-one-look shortcut to fall back on.
The method of §§1–5 is unchanged; no separate windowing procedure is needed.
