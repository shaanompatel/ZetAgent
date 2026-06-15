# M1 role-play findings — manual ingestion of attention-is-all-you-need.pdf

> **Status: M1 complete, signed off 2026-06-15.** This document is the narrative record of how
> the spec evolved through four review/validation rounds (v0.1 → v0.6). The **canonical M1
> artifacts** — the worked kasten this all converged on — now live alongside this file in
> `docs/m1-roleplay/kasten/` and `docs/m1-roleplay/brain/` (the v0.6 cold-run output, formerly
> `m1-roleplay-sonnet-2/`). The two superseded role-play sets (the author's v0.3-era set and the
> first v0.4 cold-run) were pruned in the M1-exit cleanup; their lessons are preserved in rounds
> 1–4 below. Historical path references to `m1-roleplay-sonnet-2/` etc. in the round notes refer
> to artifacts now consolidated here.

One document was ingested end-to-end by hand to validate the spec before any code. Each finding
states the spec consequence.

## F1 — First-document ingestion degenerates search-before-create (spec gap → fixed)

With an empty kasten, §6.1 steps 2–3 have nothing to grep; the only dedup
surface is the same batch of candidate claims. Two things mattered in practice:
(a) processing candidates in **dependency order** (general claims before their
instances) so links could be written at the newer note without violating
directionality — e.g. the path-length principle had to exist before the
constant-hops zettel could declare it a `prerequisite`; (b) treating same-batch
zettels as first-class search/link targets. **Spec change: §6.2 pass 2 now
mandates dependency-ordered processing and names same-batch zettels as valid
targets.**

## F2 — The relation vocabulary has no "sibling" relation, and that's fine (spec clarified)

Zettels 1 (parallelism) and 4 (path length) are two independent advantages of
the same mechanism. No relation in §5.1 honestly covers "co-members of an
argument"; the tempting move was a vague `parallels`, which is precisely the
lazy-link failure the design doc warns about. The correct resolution was **no
link** — co-membership is what structure notes are for, once the cluster is
observed. **Spec change: §5.3 now states explicitly that no link beats a forced
link and that topical co-membership belongs to structure notes.**

## F3 — Block-ID stability vs. insertion (spec ambiguity → fixed)

I numbered `^aiayn-NN` sequentially while reading. If pass 1 later inserts a
missed note mid-document, sequential renumbering would break inbound zettel
links. **Spec change: §3 now states IDs are assigned in creation order and may
appear non-monotonic in the file after insertions; never renumber.**

## F4 — Concept admission needs a bar (spec gap → fixed)

Writing `concepts.md` from one paper, the temptation is narrow entries
(softmax-saturation, weight-tying). Rule that worked: admit a concept only if
**two or more zettels could plausibly carry it** across the corpus; otherwise
use the nearest more-general concept. 11 concepts from document 1 feels right;
superlinear growth stays the rot signal. **Spec change: §4 hygiene now includes
the ≥2-plausible-zettels admission bar.**

## F5 — Harvest ratio and rejection logging worked as designed

29 literature notes → 8 zettels (~28%). The rejected candidates (results
tables, training recipe, parsing generalization) were easy calls once "will the
rest of this corpus link to it?" was the criterion — but only because the
corpus is known. Logging rejections with reasons (session log) cost little and
reads as the right audit surface. No spec change; M2 should measure whether the
ratio holds for the pipeline.

## F6 — Reading mechanics (input to M2's chunking design)

An ~11-page read covered all substantive content in one pass; references and
appendix figures were safely skipped. Pass 1 notes were writable in document
order without lookback. Larger documents (nemotron.pdf is ~5MB) will need the
explicit chunked-pass design M2 already owns.

## F7 — Anchors are coarse where density is high (accepted, watch in M2)

`(p.6, Table 1)` anchors three different zettels; page+section granularity is
sometimes one anchor for several claims. Acceptable for provenance (the span
does support each claim), but anchor-to-span verification in M2 should expect
many-claims-per-anchor rather than 1:1.

## Verdict (round 1)

The spec held up: two-pass ingestion felt natural, the formats were writable
without improvisation, typed-justified links forced real decisions (one lazy
link was caught and rejected by the justification requirement — the discipline
works). Four surgical spec revisions applied; no structural changes needed.

---

# Round 2 — after user review (→ spec v0.3)

User reviewed the v0.2 artifacts and gave six directions. How each was resolved:

## R1 — Bidirectional links (reverses Decision #5)

User: links should be added to *both* notes, not binned into traversal-time
backlinks; but an explanation is still required to keep links honest. Done:
Decision #5R. Links are now materialized at both ends, each with its own
justification phrased from that note's side (`extends`↔`extended-by`,
`instance-of`↔`generalizes`, `prerequisite`↔`prerequisite-for`; `contradicts`
and `parallels` symmetric). All 14 role-play links converted to bidirectional.
Design doc §5.2 and ROADMAP updated. **Tradeoff accepted:** this re-introduces a
bounded edit to old notes (the very thing one-way links avoided) — kept bounded
by the rule that only the append-only `## Links` section changes, never the
claim. The discipline payoff (justify the link from both sides or it isn't real)
is judged worth it. *Spec: links.md, zettels.md §8 (immutability relaxed to
"claim immutable, links append-only").*

## R2 — Drop the contradiction section

User: the dedicated contradiction-backlink mechanism is odd; not now. Done. The
`contradicted-by:` frontmatter field and the gardening materialization duty are
removed entirely. With links now bidirectional by default, `contradicts` is just
a symmetric link materialized at both ends like any other — no special case.

## R3 — Reading is not one-shot

User: the reading process shouldn't be a single linear pass (deeper work later).
Done at the spec level: ingestion.md §1 defines a multi-pass read (structural
skim → close read → recall sweep). Demonstrated: a "Pass 1b — recall sweep"
added 8 finer literature notes (^aiayn-30..37) the first read missed. Chunking
mechanics for large docs remain an explicit M2 design item.

## R4 — Notes don't cover enough

User: literature notes are OK in quality but maybe too few to capture all the
document's ideas. Done: literature-notes.md §1 makes extraction **high-recall**
("one note per distinct idea, not per section; over-capture is cheap, missed
ideas are invisible losses"). The recall sweep above is the demonstration; pass
count went 29 → 37 and could reasonably go higher. M2 should measure extraction
density.

## R5 — Zettels are too close to literature notes (the asterisked point)

User: the zettels are high-quality distillations but that is creeping into
literature-note territory; zettels should also carry richer ideas. This drove
the biggest spec change. zettels.md now defines **six kinds** (distilled,
synthesis, inference, reframing, connection, tension) with a **richness bar**
("does this add a thought, or just compress a sentence?") and states explicitly
that a kasten made only of distilled claims has failed. A `kind:` frontmatter
field makes the distribution a grep-able health signal; gardening flags a
distilled-heavy kasten. Demonstrated by adding 4 richer zettels to the role-play:
- `removing-recurrence-makes-sequence-order-a-learned-choice` (synthesis)
- `content-addressing-trades-locality-for-distance-invariance` (reframing)
- `dot-product-similarity-is-a-fragile-compatibility-primitive` (inference)
- `comparing-sequence-layers-needs-three-independent-axes` (reframing)
The two inferential zettels carry an explicit `> agent inference:` marker
separating the agent's conclusion from what the source asserts (zettels.md §5) —
the honesty guard so synthesis never gets laundered as source fact.

## R6 — Self-containment + more detailed spec, split if needed

User: spec underspecified what goes in zettels and that zettels must be
self-contained; make it better, splitting into files is fine. Done: spec split
into `docs/spec.md` (index) + `docs/spec/*.md` (9 files). zettels.md §3 makes
self-containment a hard requirement (understandable with no source/link/other-note
context; no source-deixis in prose; gloss non-common terms) and validity rule 8
adds a sampled self-containment check.

## Note on the abstraction zettel and forced links (R5 + F2 interaction)

`comparing-sequence-layers-needs-three-independent-axes` is topically clustered
with the parallelism / path-length / cost zettels, but only one honest typed
link exists (`extends` the path-length principle). Linking it to the cost and
parallelism zettels would be the vague-`parallels` failure F2 warned about, so
those were deliberately *not* made; the cluster is logged for a future structure
note instead. This is the richer-zettel case proving the same discipline.

## Verdict (round 2)

All six directions resolved; spec materially stronger and now demonstrates a
real mix of zettel altitudes, bidirectional justified links, and denser
extraction. Open for user re-review before M1 exit.

---

# Round 3 — independent cold-run validation (→ spec v0.4)

To test the *spec* rather than its author, a fresh agent (Sonnet) ingested the
same paper from scratch, following only the spec, forbidden from seeing this
`docs/m1-roleplay/` directory. Its output is in `docs/m1-roleplay-sonnet/`.

## Result: the spec works cold, and is an improvement

- The cold agent produced **15 zettels, 7 of them non-distilled** (3 reframing,
  2 synthesis, 1 inference, 1 tension). It stated plainly that without the kinds
  taxonomy and richness bar "all 15 would have been distilled." This is the
  direct evidence that R5 (richer zettels) is fixed *in the spec*, not just in
  the author's hands.
- It independently converged on the same high-leverage reframings this round-1/2
  effort produced — `attention-is-content-addressing`,
  `positional-encoding-converts-position-from-architecture-to-representation` —
  which is what you want to see: the spec, not the writer, is steering altitude.
- The disciplines bit for it too: "no link beats a forced link" caused it to
  reject lazy `parallels`; the both-ends justification caught a hollow link it
  then dropped.
- It extracted **63 literature notes vs. this effort's 37**, taking the
  high-recall mandate more seriously than the author did — a sign the spec's
  recall bar is real, and that the M2 pipeline should target the higher density.

## Spec bugs the cold run found → fixed in v0.4

- **Batch-linking mechanics (its Friction 1 & 2).** The spec read as "write B,
  append inverse to A" — which is impossible when A is also being created this
  batch. Fixed: ingestion.md §2 now has an explicit **bidirectionalization
  sweep** run after all the document's zettels exist, and dependency-order is
  downgraded from mandate to convenience (the sweep guarantees completeness).
- **Concept admission bar can't apply on document 1 (its Friction 3).** "≥2
  zettels across the corpus" is pure speculation with no corpus; it led the agent
  to mint narrow concepts (`softmax-saturation`), the exact rot the bar forbids.
  Fixed: concepts.md now has a **bootstrapping rule** — admit lazily, resolve
  uncertainty toward the more-general tag.
- **Richness bar was a warning, not a forcing function (its Friction 4 + its
  closing judgment).** An agent under pressure can ship all-distilled and pass
  every validity check. Fixed (softly): ingestion.md §2 step 1 now targets ≥1
  non-distilled zettel per document and requires logging when none is produced —
  a conscious finding, not a default. (Chose a soft forcing function over a hard
  ratio: a hard minimum would force bad zettels on documents that genuinely yield
  mostly distilled claims, a tension the cold agent itself flagged.)
- **`kind:` dominance ambiguity (its Friction 5).** Dual-kind zettels had no
  rule. Fixed: `kind:` may be a list, dominant first; counts use the first.

## Frictions acknowledged but deliberately NOT spec-changed

- Span-anchor granularity (its F8), inference-zettel quote temptation (its F7),
  link-candidate count calibration for tiny batches (its F10), orphan-tracking
  priority on document 1 (its F6): all judgment calls the spec intentionally
  leaves open; over-specifying them would be premature. Block-ID
  non-monotonicity for the harness (its F9) is a real M2 implementation note —
  carried to ROADMAP M2, not the spec.

## Verdict (round 3)

Improvement confirmed against a clean slate. The spec's strongest part (what a
zettel is — zettels.md §2–5) survived cold contact; its weakest (batch procedure
mechanics) was the thing the cold run broke, and is now fixed. M1 is ready for
exit pending user sign-off on v0.4.

---

# Round 4 — second user review (→ v0.5) + second cold-run (→ v0.6)

User reviewed both artifact sets and gave four directions. Each became a spec
change (v0.5), then a fresh Sonnet cold-run validated them and surfaced minor
gaps (v0.6). Artifacts of the new run: `docs/m1-roleplay-sonnet-2/` (now the
**canonical** M1 demonstration; the earlier two sets are superseded historical
evidence). The user asked for a clean cold run rather than hand-patching the
older zettels, so the older sets were left as-is.

## The four directions → v0.5 spec changes

- **Self-containment has two failure modes, not one.** *Dangling references*
  (e.g. "(Figures 3–5)" in the first cold-run's multi-head zettel) — fix by
  cutting, not crutching. *Unstated scope conditions* (e.g. "attention heads
  specialize…" is really "…in transformers for machine translation") — the more
  dangerous one, because the note reads fine while being quietly over-general,
  which manufactures false links later. → zettels.md §3 now separates and names
  both; validity test 8 covers scope.
- **Link `extends` monoculture.** The strongest point: ~all links were
  "extends," collapsing real distinctions (content-addressing ↔ dot-product
  fragility is `qualifies`/`contradicts`, not `extends`). Imported subsumption
  theory's anchoring triad (derivative/correlative/superordinate) as one axis and
  a richer logical-relation vocabulary as the other — but kept the *label* the
  fine-grained logical relation so the triad doesn't become a new 3-way
  monoculture. → links.md rewritten (Decision #11): `exemplifies`/`generalizes`,
  `extends`, `supports`, `qualifies`, `contradicts`, `contextualizes`,
  `parallels`, `prerequisite`; relation-diversity / hierarchy / tension health
  signals added.
- **Push harder on non-obvious notes; avoid noise.** → zettels.md §2 adds a
  relevance bar (central or genuinely interesting; reject obvious statements even
  when atomic+true+sourced) and "lead with the rich kinds" in harvesting.
- **Coverage of central machinery (the decoder gap).** → zettels.md §2 +
  ingestion.md §2 add an explicit coverage check, balanced against the relevance
  bar (skip peripheral/obvious, never central).

## What the v0.5 cold-run showed (the validation)

Following v0.5 cold, a fresh agent produced — without being told to optimize for
any of it:
- **Link diversity: `extends` only 4 of 45 links** (vs **38 of 38** in the v0.4
  cold-run). Distribution spread across `qualifies` (12), `contextualizes` (10),
  `supports`/`supported-by` (9), `exemplifies`/`generalizes` (6), `contradicts`
  (2), `prerequisite` (2). The monoculture is gone.
- **Decoder covered:** `decoder-causal-masking-converts-attention-into-
  autoregressive-generation`, `transformer-decoder-adds-cross-attention-over-
  encoder-output`.
- **Scope conditions stated** (in titles, even): `…specialize…in-transformer-
  encoder`, `…sota-translation…`.
- **8/15 non-distilled**, including **2 tension** zettels (e.g.
  `distance-invariance-vs-locality…is-unresolved`). All links bidirectional, all
  sourced, zero `parallels`, zero bare links.

So the four directions are fixed *in the spec*, not just in the author's hands.

## v0.6 fixes (gaps the v0.5 cold-run surfaced)

- **`exemplifies`/`generalizes` break the `-by` inverse convention.** The agent
  naturally coined `exemplified-by` before catching it. → links.md §2 now warns
  explicitly; ingestion.md §2.4 repeats it at the sweep.
- **Bidirectionalization sweep mechanics.** → ingestion.md §2.4 now says build
  the complete forward-link table *first*, then append inverses (don't append
  against partially-updated files).
- **Relevance vs coverage needed a counter-example.** → ingestion.md §2.1 adds
  the training recipe as the "section-length but correctly excluded" case.
- **Anchoring axis is a guardrail, not a discriminator** (its honest report). →
  links.md §1 reworded.
- **Session log had no format.** → brain.md §tier-3 adds a minimal format.

## Verdict (round 4)

The two biggest open quality risks — link monoculture and coverage gaps — are
demonstrably closed by a cold agent. The link model (Decision #11) is now the
spec's load-bearing quality mechanism and it holds. M1 is ready for exit pending
user sign-off on v0.6 + the `docs/m1-roleplay-sonnet-2/` artifacts.
