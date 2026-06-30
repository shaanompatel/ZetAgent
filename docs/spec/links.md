# Spec — Links

Links are where the kasten's compounding value lives (design doc §1, §3). Every link is
**typed**, **justified**, and **bidirectional** (Decision #5R). No bare links anywhere.

The single most common failure is a **monoculture of one relation** — labelling nearly every
link `extends` (or, just as bad, forcing everything into one anchoring bucket). `extends` is
only one kind of connection: "continues along the same line." Real knowledge also *supports*,
*contradicts*, *qualifies*, *exemplifies*, *generalizes*, and *contextualizes*. Collapsing those
into `extends` throws away exactly the structure traversal needs.

## 1. Two axes

Choosing a link means answering **two questions at once** (Decision #11):

- **Anchoring — where does this note attach?** (the subsumption-theory triad)
  - *derivative*: this note is a concrete **instance** of the target's more general claim;
  - *correlative*: this note is a **peer** of the target — it qualifies, supports, contradicts,
    or sits beside it at the same altitude;
  - *superordinate*: this note is a **higher-level** claim that organizes the target (and
    usually others) under it.
- **Logical relation — what does this note *do* to the target?** supports it, contradicts it,
  qualifies it, exemplifies it, contextualizes it, continues it.

The triad alone is too coarse to be the link label (three buckets is just a different
monoculture — almost everything is "correlative"). So **the label is the logical relation**; the
table below groups the relations by anchoring so both axes are visible when you pick one. In
practice you will usually pick the logical relation first; the anchoring axis then works as a
**guardrail** — it rules out a wrong choice (e.g. `contextualizes` for what is really a derivative
instance-of relationship) rather than discriminating among plausible logical relations. The
relation you choose must be consistent with *both* axes.

## 2. Relations and their inverses

A link records one relationship, materialized at both notes. Asymmetric relations use the inverse
label at the target so each note reads correctly on its own.

**Hierarchical (the anchoring axis proper):**

| Forward | Inverse | Anchoring | Justification must name |
|---|---|---|---|
| `exemplifies` | `generalizes` | derivative ↓ / superordinate ↑ | the instantiation (how this is a case of that) or the abstraction step |

`exemplifies`/`generalizes` are the **same edge** seen from two ends: if S `exemplifies` G, then
G `generalizes` S. Write `exemplifies` at the instance, `generalizes` at the organizing concept.
**⚠ These two words ARE each other's inverse — there is no `exemplified-by` or `generalized-by`.**
This pair is the sole exception to the `-by` inverse convention that every correlative relation
follows; the temptation to coin `exemplified-by` by analogy is a known trap. A kasten with **no**
hierarchical links is flat — a health signal (§5).

**Correlative (peer relations):**

| Forward | Inverse | Symmetric? | Justification must name |
|---|---|---|---|
| `extends` | `extended-by` | no | what this **continues/refines** along the same line — *narrowed*: use only for genuine continuation, not as a catch-all |
| `supports` | `supported-by` | no | the **evidence, argument, or mechanism** by which this strengthens the target |
| `qualifies` | `qualified-by` | no | the **limit, condition, or complication** this places on the target *without overturning it* |
| `contradicts` | `contradicts` | yes | the **incompatibility** — the two cannot both hold |
| `contextualizes` | `contextualized-by` | no | the **scope, background, or framing** this supplies for the target |
| `parallels` | `parallels` | yes | the **shared structure** (the common mechanism/abstraction), *not* mere resemblance |

**Dependency:**

| Forward | Inverse | Justification must name |
|---|---|---|
| `prerequisite` | `prerequisite-for` | the **dependency** — the target must be understood before this note makes sense |

There is still **no "related"/"see-also" relation**: vague topical kinship is the job of
structure notes ([structure-notes.md](structure-notes.md)), not a link.

**⚠ Inverse, not the same label (the #1 materialization bug).** An asymmetric relation takes its
**inverse** at the other end — `extends`↔`extended-by`, `supports`↔`supported-by`,
`qualifies`↔`qualified-by`, `contextualizes`↔`contextualized-by`, `exemplifies`↔`generalizes`,
`prerequisite`↔`prerequisite-for`. Writing the **same** label at both ends (B says `extended-by [[A]]`
*and* A says `extended-by [[B]]`; or both say `contextualizes`) is wrong — it asserts a relationship
that cannot hold in one consistent direction. **Only `contradicts` and `parallels` are symmetric**
(same label both ends). And each unordered pair carries **exactly one** relationship: if A and B
end up joined by two different relations, one is stale and must go.

### Picking the right relation — worked distinctions

- `extends` vs `qualifies`: does the new note *continue the same line* (extends) or *name a cost,
  limit, or complication* of the target (qualifies)? "Attention removes the sequential
  bottleneck" → "but it costs quadratically in sequence length" is **qualifies**, not extends:
  the cost undercuts how unqualified the win is.
- `extends` vs `generalizes`: does it add detail at the same altitude (extends) or *lift the
  claim to a higher-level principle* (generalizes)? "The √d_k fix" → "the dot-product primitive
  is fundamentally fragile" is **generalizes** (the fragility claim organizes the specific fix).
- `supports` vs `extends`: does it provide *evidence/mechanism for* the target (supports) or
  *build a further claim on top of* it (extends)? An ablation result that confirms a claim
  **supports** it.
- `qualifies` vs `contradicts`: does it *limit/condition* the target (qualifies) or assert
  something that *cannot coexist* with it (contradicts)? "Content-addressing is an elegant clean
  mechanism" `qualified-by` "its core similarity primitive is fragile" — the fragility complicates
  the clean story without making it false, so **qualifies**, not contradicts.

## 3. Bidirectional materialization

When the agent decides note B links to note A:

1. Write the forward link in B's `## Links`: `- <relation> [[A]] — <why, from B's side>.`
2. Materialize the inverse in A's `## Links`: `- <inverse> [[B]] — <why, from A's side>.`

Worked example — an `inference` zettel that lifts a `distilled` one (the exact pair an agent got
wrong in testing by reaching for `extended-by`):

```markdown
# in dot-product-similarity-is-a-fragile-compatibility-primitive.md  (the inference)
- generalizes [[scaled-dot-product-attention-divides-by-sqrt-dk]] — the fragility claim organizes
  the specific √d_k fix under a higher-level principle: the fix patches a structural limit.

# in scaled-dot-product-attention-divides-by-sqrt-dk.md  (the distilled claim)
- exemplifies [[dot-product-similarity-is-a-fragile-compatibility-primitive]] — the √d_k fix is a
  concrete instance of that fragility; the variance argument shows the problem is real.
```

Note the inverse is `generalizes`↔`exemplifies`, **not** `extended-by` and **not** the same label
twice.

Worked example — the **mirror direction** (abstract → concrete), the one the sweep gets wrong most:
you drafted the *instance* note first with `exemplifies [[the-abstraction]]`, and now the sweep
visits the abstract note to materialize the inverse. The inverse is `generalizes` — the word that
does **not** look like an inverse, which is exactly why the instinct to coin `exemplified-by` fires
here:

```markdown
# in selectivity-makes-larger-state-dimension-useful.md  (the concrete instance, drafted first)
- exemplifies [[sequence-modeling-is-context-compression-under-a-capacity-constraint]] — usable
  state capacity is one concrete case of the compression bound the general claim names.

# in sequence-modeling-is-context-compression-under-a-capacity-constraint.md  (the abstraction)
- generalizes [[selectivity-makes-larger-state-dimension-useful]] — the compression bound is the
  higher-level principle that the state-dimension result instantiates.
```

At the abstract note write `generalizes`, **never** `exemplified-by` (which does not exist) and
**never** `exemplifies` again (the same-label bug). Whenever the edge you are completing is the
hierarchical pair, stop and recall: one end says `exemplifies`, the other says `generalizes`.

In batch ingestion this happens in the **bidirectionalization sweep** ([ingestion.md](ingestion.md)
§2 step 4), after all the document's zettels exist; that step's four reconcile rules (inverse-not-
same-label, skip-if-already-present, one-relationship-per-pair, corrections-touch-both-ends) are
what keep the sweep from introducing duplicate or conflicting edges. Both justifications are
required and must each say something specific. Being forced to justify the link *from A's side too*
is the honesty check — if you cannot write a true, specific reason a reader of A would want B, the
link is not real.

Appending the inverse to A is permitted by the zettel immutability rule
([zettels.md](zettels.md) §8): the `## Links` section is append-only; A's claim is untouched.

## 4. Quality bar

Every link (each end) must survive:

1. *Would a reader of this note genuinely want the other?*
2. *Does the justification say something specific?* ("related to," "also discusses," "see also" fail.)
3. *Is the relation the most accurate one available?* Reaching for `extends` because it always
   fits is the monoculture failure. If two relations seem to fit, the more specific one is
   usually right (`qualifies` over `extends`; `generalizes` over `extends`).

**No link beats a forced link.** When no relation honestly fits but two claims feel connected,
make no link. Their co-membership is a job for a **structure note**, which gardening creates from
the kasten graph ([structure-notes.md](structure-notes.md)) — not a reason to force a typed link,
and not something to record in the brain.

## 5. Health signals (reported by the validity / health script; acted on by gardening)

- **Relation diversity.** If `extends`/`extended-by` is more than ~half of all links, the kasten
  is probably under-discriminating — re-audit (this is the monoculture alarm).
- **Hierarchy present.** Near-zero `exemplifies`/`generalizes` means a flat kasten with no
  organizing concepts.
- **Tension present.** Near-zero `qualifies`/`contradicts` means a suspiciously agreeable kasten;
  real bodies of knowledge contain limits and conflicts.
- **`parallels` rate.** A rising `parallels` base rate signals lazy linking (design doc §7).

## 6. Traversal

Because links are materialized at both ends, traversal reads a note's `## Links` and gets both its
outbound and inbound edges directly from the file — and now also *what kind* of edge each is, so a
traverser can prefer (say) `supports`/`generalizes` edges when building an argument and
`qualifies`/`contradicts` edges when stress-testing one. Obsidian's backlink pane and graph view
render the network.
