# Spec — Concept vocabulary

`kasten/concepts.md` is the single canonical vocabulary. A concept not in this file does not
exist. Its job is dedup: shared concept tags let plain grep catch semantically-same /
lexically-different zettels, and the alias lists let grep bridge a new document's wording to
known concepts.

## File format

```markdown
---
type: concepts
---

# Concept vocabulary

One entry per concept, alphabetical:
`- **<canonical>** — <one-line definition>. *aliases:* <comma list>`

- **attention** — output as a sum of values weighted by query–key compatibility. *aliases:* attention mechanism, dot-product attention, scaled dot-product attention
- **content-addressing** — retrieval keyed on content match rather than position. *aliases:* associative retrieval, soft lookup, kv-matching
```

- Canonical names are kebab-case-safe (usable in filenames and tags).
- Definitions are one line; aliases serve grep — when a document uses a different word for a
  known concept, append that word to the alias list (cheap, append-only).

## Admission bar

Add a concept only if **two or more zettels could plausibly carry it** across the corpus.
Otherwise tag with the nearest more-general existing concept. Narrow, one-off concepts
(`softmax-saturation`, `weight-tying`) are vocabulary rot in seed form. Vocabulary size should
grow **sublinearly** with documents; superlinear growth is a rot signal (design doc §7).

**Bootstrapping (early documents).** On the first documents the "across the corpus" test is
necessarily speculative — there is no corpus yet to check against. Resolve that uncertainty
toward *not* admitting: add a concept **lazily**, when a second zettel actually needs it, rather
than pre-admitting on a guess that some future document will. Until then, tag with the nearest
more-general existing concept (a too-broad tag is cheap to refine later; an over-precise
one-off tag minted on document 1 is exactly the rot the bar exists to prevent). A concept that
ends up tagging zero or one zettel after a few documents is a candidate for pruning by gardening.

## Search-before-create applies to concepts

Before adding a concept, grep canonical names *and* alias lists for the term and its
near-synonyms. Adding a synonym of an existing concept as a new entry is the vocabulary failure
mode — the thing that breaks grep-based dedup.

## Hygiene (a gardening duty — see [gardening.md](gardening.md))

- Merge synonymous entries, re-tagging affected zettels.
- Prune concepts no zettel uses.
- Flag entries whose definitions have drifted from how zettels actually use them.
