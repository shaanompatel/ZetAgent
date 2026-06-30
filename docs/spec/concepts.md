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

Add a concept when it names a **reusable kind of thing** — a distinction you'd expect more than
one claim to be about — not a single zettel's specific claim. The test is **judgment about the
distinction**, not a forecast of an exact count: ask "is this the sort of thing other claims will
be about?", not "will a second zettel literally appear?". A genuine cluster seed is worth minting
even when only one zettel carries it today; a label that only ever restates one zettel's
particular claim (`softmax-saturation`, `weight-tying`) is vocabulary rot no matter how it is
dressed. Vocabulary should still grow **sublinearly** with documents; superlinear growth is a rot
signal (design doc §7).

This judgment is cheap to get wrong in *either* direction, because two safety nets catch the two
errors — so neither needs to be feared into paralysis:

- **Over-creation is caught retrospectively.** A concept that still tags zero or one zettel after
  a few documents is noise; gardening prunes it (and retags the one). Detection is a deterministic
  usage count — reliable and cheap.
- **Under-creation is prevented at mint time by the backfill sweep (below).** Because minting
  reaches *backward* over the existing kasten, you never have to predict the future to avoid
  scattering a latent cluster.

**Bias toward minting the distinction when judgment is balanced.** Of the two errors,
under-coverage is the more dangerous: a real cluster left scattered under generic tags is nearly
invisible (nothing greps a *latent* cluster) and expensive to repair, whereas over-creation is one
count away from detection. Folding a real distinction into its broad parent is also what inflates
broad tags into non-discriminating noise (see *Over-broad tags* below). So do not resolve
uncertainty by reflex toward the broader tag — but judgment, not eagerness, is still central: mint
a distinction you can name as a reusable kind, not every passing term.

## Mint with a backfill sweep

When you add a concept, **immediately grep its canonical name and aliases across the existing
kasten and retag every prior zettel that matches.** Minting is retrospective: the concept attaches
to the claims already written, not only to the one in front of you. This is what removes the
forecasting burden — you need not bet that "a second zettel will come"; you mint when a real
distinction appears, and the sweep captures whatever is already there. A concept minted on
document 3 that backfills two document-1 zettels was correctly minted, just late — lateness costs
nothing.

## Over-broad tags are the other failure mode

A concept that ends up on a large majority of zettels (e.g. `sequence-modeling` in a corpus that
is *entirely* about sequence models) has no discriminating power: searching it returns most of the
kasten, defeating both grep-based dedup and retrieval. Over-broad tags are usually the *symptom*
of avoided minting — claims that wanted a specific concept got the nearest broad parent instead.
Treat a tag covering most of the kasten as a gardening flag: either split it into the specific
concepts its members actually share, or, if it names no real distinction in this corpus, retire
it. Under-coverage and over-broadness are two faces of the same timidity about minting.

## Search-before-create applies to concepts

Before adding a concept, grep canonical names *and* alias lists for the term and its
near-synonyms. Adding a synonym of an existing concept as a new entry is the vocabulary failure
mode — the thing that breaks grep-based dedup.

## Hygiene (a gardening duty — see [gardening.md](gardening.md))

- Merge synonymous entries, re-tagging affected zettels.
- Prune concepts that tag zero or one zettel after a few documents (the over-creation net).
- **Flag over-broad concepts** that tag a large majority of the kasten — split into the specific
  distinctions their members share, or retire if they name no real distinction here.
- When a prune/merge/split or a late mint changes the vocabulary, run the **backfill sweep** so
  the change reaches retroactively across already-written zettels, not just future ones.
- Flag entries whose definitions have drifted from how zettels actually use them.
