# Spec — Concept vocabulary

`kasten/concepts.md` is the canonical vocabulary for tagging zettels. Every concept tag on every
zettel must exist in this file **at the moment the tag is written** — not added retroactively
later in the same ingestion, and not merely planned for a future pass. If a needed concept isn't
in the file yet, mint it (see below) and add the entry *before or as part of* tagging the zettel
with it; do not defer concepts.md maintenance to a batch pass at the end of ingestion. The
vocabulary serves two purposes:

- **Searchability.** Tags are grep-able: pulling the `X` pile is a plain-text search, used for
  retrieval, dedup checks, and cluster detection. A concept earns its place by being something
  someone would genuinely pull the pile for.
- **Vocabulary normalization.** Different documents express the same idea in different surface
  language. A shared canonical vocabulary tightens connections across sources that would
  otherwise never grep together.

Concepts are the **cheap** co-membership layer: automatic, flat, unexplained. Curated
co-membership with stated roles lives in [structure notes](structure-notes.md). The two
interact — tag co-occurrence is a primary discovery signal for new structure notes — but they are
different tools and neither substitutes for the other.

## File format

```markdown
---
type: concepts
---

# Concept vocabulary

One entry per concept, alphabetical:
`- **<canonical>** — <one-line definition>. *aliases:* <comma list>`

- **attention** — output as a sum of values weighted by query–key compatibility.
- **content-addressing** — retrieval keyed on content match rather than position. *aliases:* associative-lookup
```

- Canonical names are kebab-case-safe (usable in filenames, tags, and grep patterns).
- Definitions are **one line**. This is a forcing function: a distinction that cannot be defined
  in one line is not yet crisp enough to be a concept.
- Aliases capture surface variants and near-synonyms encountered in sources. Zettels always tag
  the **canonical** name; aliases exist so a minter checking "does this concept already exist?"
  finds it under whatever wording the current document uses.

## Ownership: concepts are writable by ingestion, maintained by gardening

This is the deliberate asymmetry with structure notes. Structure notes are expensive and
gardening-only; concepts are cheap enough that **ingestion may mint and tag directly**, because
tagging must happen at zettel-writing time and a missing concept blocks it. In practice this
means: the moment you need a tag that doesn't yet exist, you stop and add it to `concepts.md`
right then, so the entry exists before (or in the same edit as) the zettel that carries it —
concepts.md is never a to-do list to reconcile once ingestion is otherwise finished. The balancing
controls:

- Minting carries the justification burden below — cheap in the moment, expensive forever.
- Every vocabulary change is subject to gardening review: usage counts, merges, splits, prunes.
  Nothing ingestion mints is permanent until it has survived a few gardening passes.
- Gardening is the **only** agent that may merge, split, rename, retire, or edit definitions —
  operations that require the broad view.

## Using existing concepts as tags

For each new zettel, scan the vocabulary (including aliases) before considering a mint. The move
is to stop asking "is this note about concept X?" and ask instead "when future-me pulls the X
pile to think about X, do I want this note sitting in it?"

Three tests, applied while writing the zettel:

- **The substitution test:** can you state this note's core move using the existing concept
  without flinching? If describing it as "an X note" requires a silent "…well, sort of, it's
  more like—", the fit is loose and you're about to over-lump.
- **The retrieval test:** six months out, hunting for this note, is X a term you'd actually
  reach for? If X isn't how you'd look, it isn't the right tag no matter how topically accurate
  it is.
- **The pile-coherence test:** does adding this note make the X pile better to browse, or does
  it dilute it? If, scanning the pile later, you'd hit this note and think "why is this here?",
  it's diluting. A concept that tags 200 notes indiscriminately is functionally the same as no
  tag at all.

Pass all three → reuse, done. That is the outcome you want most of the time.

Tag discipline per zettel: typically **1–4 concepts**. A zettel is an atomic claim; if it
honestly needs six tags, either the zettel isn't atomic or the tags are being used as prose
keywords rather than pile membership.

## Minting new concepts

Reuse first, always. But when no existing concept passes the three tests, minting is sometimes
the right move — and because minting is cheap in the moment and expensive forever, it must be
justified against these criteria:

- **It names a reusable kind of thing.** A distinction you'd expect *more than one claim* to be
  about — not a single zettel's specific claim. The test is **judgment about the distinction**,
  not a forecast of an exact count: ask "is this the sort of thing other claims will be about?",
  not "will a second zettel literally appear?". A genuine cluster seed is worth minting even
  when only one zettel carries it today; a label that only ever restates one zettel's particular
  claim (`softmax-saturation`, `weight-tying`) is vocabulary rot no matter how it is dressed.
- **Proper scope.** The two chronic failures are opposite: too fine (the claim-restatement
  above) and too coarse (a label for the corpus's whole subject matter, which will tag
  everything and discriminate nothing). The scope test is the imagined pile: picture the zettels
  this concept would gather across the next several documents. If the pile is one note forever,
  too fine. If the pile is most of the kasten, too coarse. A good concept's pile is browsable
  and coherent.
- **Not a synonym in disguise.** If the candidate is a near-miss of an existing concept, the
  correct mint is an **alias** on the existing entry, not a new entry. New entries are for new
  distinctions, not new wordings.
- **One-line definable.** If the definition needs qualifications, the distinction isn't crisp.

Vocabulary should grow **sublinearly** with documents; superlinear growth could be a rot signal.

### The two errors and their safety nets

This judgment is cheap to get wrong in *either* direction, because a safety net catches each
error — so neither needs to be feared into paralysis:

- **Over-creation is caught retrospectively.** A concept that still tags zero or one zettel
  after a few documents is noise; gardening prunes it (and retags the orphan). Detection is a
  deterministic usage count — reliable and cheap.
- **Under-creation is repaired at mint time by the backfill sweep (below).** Because minting
  reaches *backward* over the existing kasten, you never have to predict the future to avoid
  scattering a latent cluster: the moment the distinction is named, its existing members are
  gathered.

**Bias toward minting the distinction when judgment is balanced.** Of the two errors,
under-coverage is the more dangerous: a real cluster left scattered under generic tags is nearly
invisible (nothing greps a *latent* cluster) and expensive to repair, whereas over-creation is
one count away from detection. Folding a real distinction into its broad parent is also what
inflates broad tags into non-discriminating noise (see below). So do not resolve uncertainty by
reflex toward the broader tag — but judgment, not eagerness, is still central: mint a
distinction you can name as a reusable kind, not every passing term.

## Over-broad tags are the other failure mode

A concept that ends up on a large majority of zettels (e.g. `sequence-modeling` in a corpus that
is *entirely* about sequence models) has no discriminating power: searching it returns most of
the kasten, defeating both grep-based dedup and retrieval. Over-broad tags are usually the
*symptom* of avoided minting — claims that wanted a specific concept got the nearest broad
parent instead. Treat a tag covering most of the kasten as a gardening flag: either split it
into the specific concepts its members actually share, or, if it names no real distinction in
this corpus, retire it. Under-coverage and over-broadness are two faces of the same timidity
about minting.

## The backfill sweep

The backfill sweep is what makes vocabulary changes **retroactive** — without it, every mint,
merge, or split silently forks the kasten into "tagged under the old regime" and "tagged under
the new," and grep stops meaning anything.

**Triggers:** minting a new concept; and any gardening merge, split, rename, or retire.

**Procedure:**

1. Build a search set: the concept's canonical name, its aliases, and — for splits — the
   over-broad parent's current pile.
2. Grep the kasten for the search set (titles, bodies, existing tags). This is deliberately a
   cheap deterministic pass, not a full re-read.
3. Judge each hit with the same three tests used for tagging (substitution, retrieval,
   pile-coherence). Passing hits are retagged; the sweep adds the new concept and, where a
   merge/split/retire dictates, removes the superseded one.
4. Record the sweep (concept, trigger, zettels touched) so gardening can audit vocabulary churn.

At mint time, the minter (ingestion) runs the sweep in this cheap grep-scoped form; gardening
re-verifies recent mints and their sweeps on its next pass with the benefit of the broad view.
Gardening-initiated changes (merges, splits) run the sweep as part of the change itself — a
merge or split is not complete until affected zettels are retagged.

## Hygiene (a gardening duty — see [gardening.md](gardening.md))

Per gardening run, over the vocabulary:

1. **Usage census.** Count zettels per concept (deterministic grep). This single table drives
   most of the following checks.
2. **Prune** concepts still tagging zero or one zettel after many ingests (the over-creation
   net); retag the orphan under the nearest surviving concept if any fits.
3. **Merge** synonymous entries — signals: definitions that read the same, piles that
   substantially overlap, or two concepts that co-occur on nearly every zettel that carries
   either. Keep the better canonical name, demote the other to an alias, run the sweep.
4. **Flag and split over-broad concepts** tagging a large majority of the kasten — split into
   the specific distinctions their members actually share, or retire if they name no real
   distinction in this corpus. Run the sweep.
5. **Drift check.** Flag entries whose one-line definition no longer matches how zettels
   actually use the tag; rewrite the definition to match real usage, or split if usage has
   genuinely forked into two distinctions.
6. **Growth check.** Compare vocabulary size against document count; superlinear growth means
   recent minting has been too loose — tighten review of recent mints.
7. **Verify recent mints** and their mint-time backfill sweeps.

Every prune/merge/split/retire and every late mint ends with the **backfill sweep**, so the
change reaches retroactively across already-written zettels, not just future ones.

## Anti-patterns

- **The claim-restatement mint.** A concept that is one zettel's thesis wearing a tag costume.
  It will sit at usage-count one forever.
- **The synonym mint.** A new entry that should have been an alias. Splits one pile into two
  that neither greps the other.
- **The broad-parent reflex.** Resolving every uncertain mint decision toward the existing
  broader tag — the root cause of both scattered clusters and non-discriminating mega-tags.
- **Keyword spray.** Six-plus tags on one zettel, treating concepts as search keywords instead
  of pile membership. Piles built this way fail the coherence test from both directions.
- **The silent rename.** Changing a canonical name or definition without running the backfill
  sweep, forking the kasten's history.
- **Definition drift tolerated.** Letting the written definition and actual usage diverge until
  the entry documents a concept nobody is using.