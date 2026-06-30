# M3 stress findings — 5-document growing-kasten gauge

**Date:** 2026-06-22
**What this is:** observations from running the current spec (v0.9) cold against a *growing*
shared kasten — the first time search-before-create and cross-document linking were exercised
against a non-empty kasten (M1/M2 always started empty). Not a spec revision yet; this is the
evidence base for the M3 spec additions.

## Setup

Five sequential cold **Sonnet** subagents, each given the spec + the existing kasten state + one
source document, ingesting into a single shared kasten at `docs/m3-stress/`. Order chosen to ramp
dedup and linking pressure:

1. `attention-is-all-you-need` — foundation (empty-kasten baseline)
2. `mambda` (Mamba) — first cross-doc test (SSMs vs attention)
3. `gdn` (gated delta networks) — link-breadth test (sits between attention and SSMs)
4. `mamba-study` — peak dedup pressure (empirical study of Mamba-class models; same territory as #2)
5. `nemotron` — large applied report; linking into a mature kasten + large-doc reading

`eval/validate.py` was run after every ingest as a between-step gate.

## Final state

| Metric | Value |
|---|---|
| Zettels | 37 (new per doc: **12 → 9 → 7 → 5 → 4**) |
| Concepts | 15 (growth: **9 → 13 → 14 → 15 → 15**) |
| Literature notes | 5 |
| Structure notes | 1 |
| Link pairs | 87 (174 endpoints) |
| **Cross-document link pairs** | **48 (~55% of all links)** |
| Orphans | 0 |
| Validator | PASS — **but with 4 corrupted lines it cannot detect** (see B2) |
| Near-duplicate flags | 261 shared-tag pairs |

---

## A. What held (the non-embedding / structural approach is viable)

### A1. Compounding showed up qualitatively
New-zettel curve **12 → 9 → 7 → 5 → 4** and sublinear concept growth (**9 → 13 → 14 → 15 → 15**,
the last two docs adding one concept between them). Later documents increasingly *linked and
merged* into existing structure rather than spawning new atomic claims — the compounding behavior
the project bets on, with no mechanism engineered for it. **Caveat — see C3:** this same curve may
also reflect *over-conservatism* about creating notes; the decline is ambiguous and needs a
targeted check (what was rejected, and was the rejection right?).

### A2. Dedup discipline held
Correct merges (mamba-study folded 3 restated claims rather than duplicating), **0 silent
duplicates** across all 5 docs, every link/extend/merge/create decision logged. The hardest calls
(ICL knowledge-vs-routing; fuzzy-memory vs. collisions) resolved correctly — and only *after* full
candidate reads, which reversed two near-merges to creates.

### A3. Cross-document link quality is genuinely high (~42/48)
Accurate relation choice, both-end justifications each saying something specific, real connections.
The standouts are the **cross-domain structural parallels that tag-grep could never surface**
(diverging surface vocabulary):
- decoder causal-masking `parallels` SSM train/inference duality — same asymmetry, different mechanism.
- LTI-SSMs `parallels` attention quadratic cost — "mirror-image problems… bounded by the same
  tradeoff from opposite ends."
- linear-attention collisions `parallels` SSM bounded-state retrieval (gdn ↔ mamba-study, two
  papers that never cite each other) — "both bounded-state retrieval-precision failures."
- quantization-error `qualifies` the state/KV-cache tradeoff — "corrects a false symmetry."

The `qualifies`-heavy mamba-study links are a particular strength: they *scope* claims rather than
collapsing to a lazy `extends`. Hierarchical `exemplifies`/`generalizes` pairs were labeled
correctly (no same-label bug in the cross-doc set). **Mechanism note:** these were found by reading
the *neighborhood of abstraction/hub zettels* (esp. `sequence-modeling-is-context-compression`),
not by grep — direct evidence that hub zettels are the retrieval substrate.

### A4. The validate → agent-repair loop works
After doc 3's corruption, feeding the exact validator output to a fresh repair subagent fixed all
7 flagged lines and drove the validator back to PASS. This is a viable M3 gate mechanism — with the
caveat in B2 that the validator must actually be able to *see* the defect.

### A5. Append-only fix confirmed (your observation)
Doc 3 corrupted pre-existing link blocks; adding an explicit **"append only your inverse line;
never rewrite, reorder, or touch sibling link lines"** instruction to docs 4–5 produced **zero**
sweep damage. Confirms the corruption was a **spec-clarity gap, not an inherent hazard**. → cheap
`ingestion.md` fix.

---

## B. What broke / must be fixed

### B1. The bidirectionalization sweep corrupts shared files [High — fix known]
Doc 3 silently destroyed doc 2's justifications by *rewriting* a pre-existing zettel's `## Links`
block while appending its own inverse. Caught only by the validator (7 empty-justification
failures). **Fix:** the append-only rule from A5, written into `ingestion.md §2 step 4` and
`links.md §3`. Status: **verified effective** on docs 4–5; needs to be folded into the spec.

### B2. Validator blind spot — rule 3 checks *presence*, not *singularity* [High]
4 link lines survived with a **second, misplaced justification clause** that belongs to a
*different* link on the same zettel (residual doc-3 corruption). Rule 3 sees a non-empty
justification and passes. **Consequence:** my "repair → PASS → clean base" was only
*validator-clean*; these 4 propagated into docs 4–5. The corrupted lines:
- `attention-quadratic-cost-defines-a-decade-of-efficiency-research.md:21` (stray "Mamba is a
  partial answer…" clause)
- `self-attention-achieves-constant-sequential-depth-at-quadratic-sequence-cost.md:23` (stray
  "O(n²)…SSM state…two faces" clause)
- `decoder-causal-masking-enables-parallel-training-with-autoregressive-generation.md:18` (stray
  recurrence-convolution-duality clause)
- `gated-delta-rule-unifies-memory-erasure-and-targeted-write-as-orthogonal-axes.md:19` (stray
  fast-weight clause)

**Fix:** (a) repair the 4 lines; (b) add a validator check for a link line carrying a second
justification clause. This is tricky — em-dashes appear legitimately mid-justification — so the
detectable signal is that the **stray clause duplicates another link's justification** (verbatim or
near-verbatim) elsewhere in the kasten. Status: **open.**

### B3. Retrieval is O(n) with no index — the central scaling bottleneck [Blocker for scale] (your observation)
Every ingest scans linearly: reads `concepts.md` in full, lists all `kasten/zettels/`, and per
candidate runs title-grep + tag-grep across all zettels, then reads the **top ≤10** fully. Two
hard limits compound:
- **O(n) per ingest** — listing/greps scale with kasten size; at hundreds–thousands of zettels
  this is linear cost on every document and every candidate.
- **The ≤10-candidate read budget is a recall ceiling** — "tight but adequate" at 28–33 zettels
  *on-topic* (mamba-study fully exercised it); fine for off-topic nemotron only because few
  candidates matched. At hundreds of zettels a broad concept (`content-addressing`,
  `sequence-modeling`) returns >10 grep hits and the agent must **guess which 10 to read** — good
  candidates get missed by construction.

**Fix direction (→ design):** make hubs/structure notes an **active retrieval index** and give the
brain a real cluster-map, so search-before-create becomes "find the relevant hub, traverse its
neighborhood" (sublinear, higher-recall) instead of "grep every tag, read top 10." This is the
core M3 spec problem.

### B4. The near-duplicate health signal does not scale [Medium]
`≥2 shared concept tags` flagged **261 pairs** at 37 zettels — noise, not signal, in a topically
cohesive kasten. **Fix:** replace with a structural-locality signal (e.g. shared hub membership,
link-distance, or title/claim similarity) once the hub layer exists.

### B5. Hub over-attraction / junk-drawer risk [Medium] — a risk of the strategy we're adopting
The `sequence-modeling-is-context-compression` hub is so central it pulls in marginal claims via a
*metaphorical* sense of "compression," dressed as a hierarchical relation:
- `generalizes [[latentmoe-reduces-hidden-dimension…]]` — MoE dimensionality reduction isn't
  *context* compression; the justification literally says "analogous to."
- `exemplified-by [[shared-weight-mtp-head…]]` — multi-token prediction isn't compression under a
  capacity constraint.

In both, a loose `parallels`-grade analogy was labeled `generalizes`/`exemplifies`. This is the
failure mode of "abstraction zettels as retrieval substrate": a popular hub accretes dilutive
members and loses precision. **Fix (→ design):** a precision guard on the hierarchical axis — an
`exemplifies`/`generalizes` edge must be a true instance-of, not "shares a theme"; theme-kinship
belongs in a structure note, not a hierarchical link.

### B6. Structure-note creation/maintenance is unreliable [High] (your observation)
The single MOC that emerged was **agent self-prompted** with a back-filled `prompted-by:` citation;
`brain/core.md` sits essentially empty — the spec's "brain observes a cluster" trigger has **no
actual machinery**. Doc 5 *edited* the existing structure note (added entries, extended
`prompted-by`), which is unreviewed mutation by a single ingesting agent. Left as-is this is
**prone to hallucinated prompts and silent degradation over time** (each ingest can rewrite the MOC
with no audit). **Fix (→ design):** either (a) build a real, observable trigger (brain records
cluster observations across sessions; structure notes are created/extended only from those
records, never from an ingesting agent's in-the-moment judgment), or (b) make MOC edits append-only
and validator-checked like zettel links. Decide in the M3 design.

---

## C. Open questions / things to check before finalizing the design

- **C1.** Is the **12→9→7→5→4** decline healthy compounding (A1) or **over-conservatism** about new
  notes (your observation)? Targeted check: re-examine the rejected/merged candidates in docs 4–5 —
  were any genuinely-new rich claims wrongly suppressed by an eager merge? This determines whether
  search-before-create's bias needs rebalancing toward create.
- **C2.** Did the corrupted/stretch links (B2, B5) distort traversal? Spot-check whether the hub's
  dilutive members would mislead a task-time traverser.
- **C3.** How much of A2/A3's quality depended on each agent being *fresh and careful* on a small
  kasten? The mechanical failures (B1, B2) are exactly what a busier agent on a larger kasten would
  produce more of — argues for leaning on the deterministic validator, not agent diligence.

## D. Concrete fix list (actionable)

1. **[spec]** `ingestion.md §2 step 4` + `links.md §3`: add the append-only sweep rule (B1/A5).
2. **[code]** `eval/validate.py`: detect duplicated/misplaced justification clauses (B2).
3. **[data]** Repair the 4 corrupted lines in this kasten (B2).
4. **[design]** Hub/structure-note retrieval index + brain cluster-map to make search-before-create
   sublinear and higher-recall (B3).
5. **[design]** Precision guard on the hierarchical link axis (B5).
6. **[design]** Real, auditable structure-note trigger + maintenance discipline (B6).
7. **[code/design]** Replace the `≥2 shared tags` near-dup signal with a structural one (B4).
8. **[check]** Audit whether search-before-create is over-merging (C1).
9. **[spec]** ✅ `concepts.md` admission bar reframed (judgment-not-forecast + backfill sweep +
   bias-to-mint + over-broad flag) — spec **v0.10**, applied 2026-06-30. See section E.
10. **[spec]** ✅ B6 resolved — structure notes decoupled from the brain, moved to gardening
    (kasten-graph-driven, append-only candidate proposals from ingestion, dilution guard) — spec
    **v0.11**, applied 2026-06-30. See section F.

---

## E. Concept vocabulary & tagging evaluation (2026-06-30)

Targeted review of `kasten/concepts.md` (15 concepts) and how they tag the 37 zettels — appropriate /
quality / sufficient, weighing **under-coverage** (a tag missing where it belongs) vs **over-coverage**
(too many / repetitive / non-discriminating tags that muddy tag-search).

**Healthy.** Vocabulary size and growth pass the rot test — 15 concepts over 5 docs, sublinear
(**9 → 13 → 14 → 15 → 15**). Per-zettel tag count is fine (mean ~3.4; dist 2:6, 3:11, 4:19, 5:1) — the
problem is *which* tags, not how many. The core split (`attention` 19, `state-space-model` 16,
`recurrence` 14, `selectivity` 10) genuinely discriminates. Positive: tagging beat *linking* on the B5
hub stretch — `latentmoe…` and `shared-weight-mtp…` were correctly **not** tagged `context-compression`
even though they were (wrongly) hierarchically linked to the compression hub.

**Over-coverage — the headline.** `sequence-modeling` tags **24/37 (65%)**. In an all-sequence-models
corpus this discriminates nothing; grepping it returns two-thirds of the kasten. It is also the hidden
driver of **B4**: the over-broad tags inflate co-occurrence (`sequence-modeling` alone → C(24,2)=276
pairs), so the 261 near-dup flags are partly *manufactured by non-discriminating tags*, not just an
unscalable signal. → restrict to zettels actually *about* the sequence-modeling framing, or retire.

**Rot.** `encoder-decoder` tags exactly **1** zettel — the admission-bar/prune case (old line 41). Prune
or fold into `transformer`. `multi-head-attention` (2) and `linear-time-invariance` (2) meet the literal
bar but each *always* co-occurs with its parent and never alone — fold-up candidates, lower priority.

**Under-coverage.** `hybrid-architecture` is **missing** despite a clean 4-zettel cluster
(`global-attention-in-hybrid…`, `hybrid-linear-recurrence…`, `hybrid-model-quality…`,
`hybrid-ssm-transformer…`) that shares only generic tags — nothing greps it as a unit. Strongest
sufficiency gap; comfortably clears ≥2. (MoE, MTP correctly stayed un-minted at 1 zettel each — the bar
working.)

**Root-cause → spec fix (D9, v0.10).** The v0.9 lazy bias ("resolve uncertainty toward *not* admitting"
+ "tag with the nearest broader concept") produced **all three** symptoms at once: it under-creates the
real cluster (`hybrid-architecture`), and the broad-parent fallback inflates the non-discriminating tag
(`sequence-modeling`). The key asymmetry: over-creation is *detectable* (a usage count) and cheap to
prune; under-coverage is *invisible* (nothing greps a latent cluster) and dear to repair. Fix: admission
becomes **judgment about whether the concept names a reusable kind** (not a ≥2 forecast); the ≥2 test is
recast as the retrospective prune net; minting carries a **backfill sweep** (grep aliases, retag prior
matches) so a *late* mint captures the past and no future-use prediction is needed; explicit **bias to
mint the distinction** when balanced; new **over-broad-tag** gardening flag. Judgment stays central — the
nets make errors cheap, they don't license eager minting.

**Not yet applied to this kasten's data** (spec-only change so far): retiring/restricting
`sequence-modeling`, pruning `encoder-decoder`, minting+backfilling `hybrid-architecture`. Optional M3
data-repair, separate from the spec amendment.

---

## F. Structure-note creation/maintenance redesign (2026-06-22 obs → 2026-06-30 fix)

Resolves **B6**. The single MOC produced (`structure/context-compression-and-memory-management-in-sequence-models.md`)
is a **good artifact, made by a fake process**: the cross-architecture content is genuinely strong
(14 well-chosen members, real role lines, spans all 5 papers), but its `prompted-by:` cites
`brain/log/...` "cluster observations" the **same ingesting agent back-filled** that session (the
brain trigger was unbuilt — brain is now M5), it was **self-prompted** in-the-moment, and **doc 5 mutated it
unreviewed** (the B1 corruption class). C3 applies: it looked fine only because the agent was fresh
and careful on a small kasten.

**Root cause.** The spec triggered MOCs off "the *brain* has observed a cluster." But a structure
note maps the **kasten's own** graph — the cluster signal lives in links/concepts, computable
without the brain. The brain was only standing in for the *laziness* property ("observed across >1
ingestion"); **gardening supplies that natively** (runs after many ingestions, no in-the-moment
pressure).

**Decision (user, 2026-06-30): kasten-graph-driven, owned by gardening, no brain.** Plus (Decision
#18): pull the **whole gardener up to become the next milestone (M4)**, scoped to the kasten only
(brain upkeep stays in the M5 consolidation pass), splitting M3 around it.

**Design (spec v0.11):**
- **Gardening owns** MOC creation + curation, from a **deterministic kasten-graph cluster signal**
  (the structural successor to the `≥2 shared tags` near-dup signal of B4 — same machinery, now put
  to work). `prompted-by:` cites that *recomputable* signal, so the validator can flag a MOC whose
  cluster no longer holds.
- **Ingestion may only append** a wikilink to a quarantined `## Candidates (unreviewed)` section —
  never the curated list/prose/order, never create. (The `inbox.md` pattern for MOCs; answers "can
  ingestion add to hubs?" — yes, into a holding pen only.) A genuinely-belonging zettel is caught by
  the graph signal anyway via its links/tags.
- **Dilution guard** at promotion: a curated member must be a true cluster member, not a metaphorical
  stretch (the `latentmoe`/`mtp`-into-*context*-compression failure, B5). Same precision bar as the
  hierarchical link axis.

**Open / deferred:** detection threshold + exact density metric (left to the gardening procedure
build); whether to also run a structure-note garden pass over *this* m3-stress kasten to regenerate
the one MOC's provenance honestly (optional data-repair, like the §E concept fixes).
