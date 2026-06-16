# Spec — Ingestion, reading, search-before-create, task-time capture

## 1. Reading process (multi-pass, not one-shot)

A document is not read in a single linear pass. Reading produces the literature notes
([literature-notes.md](literature-notes.md)), whose discipline is high recall, and recall
requires more than one look. The intended process:

- **Pass 0 — structural skim.** Read abstract/intro, headings, figures and their captions,
  tables, conclusion. Produce a map of the document's regions and its main claims. No notes yet
  beyond a skeleton; the goal is orientation so later reading knows what matters and where.
- **Pass 1 — close read, region by region.** Read each region carefully and write literature
  notes at high recall (one per distinct idea). Faithful only — no distillation.
- **Pass 1b — recall sweep.** Re-scan for ideas missed on first read: things that only make
  sense in hindsight, cross-references resolved later in the document, caveats in footnotes,
  ideas implied by figures/tables not stated in prose. Added notes take the next block IDs
  (creation-order; never renumber).

The mechanics of chunking very large documents (e.g. token-budget-driven windowing) are an **M2
design item**; this spec fixes the *artifact* (high-recall literature notes) and the *shape*
(skim → close read → recall sweep), not the chunking implementation. The reading approach is to
be designed and tested deliberately in M2 — even small behaviors here matter (design doc §7).

**Invariant:** no zettel exists before its literature notes do. Pass 2 reads literature notes,
not the source — except to verify an anchor.

## 2. Two-pass ingestion

**Pass 1 — literature notes (faithful).** Read the document per §1, producing the literature
file. No kasten searches, no linking, no distillation judgment — fidelity, coverage, anchors.

**Pass 2 — zettels (distilled + synthesized).** With the completed literature file in hand:

1. **Harvest candidate claims.** Walk the literature notes and list candidate atomic claims
   worth keeping, judged for **durability and richness** ("will this matter beyond this paper?
   does it add a thought, or just compress a sentence?" — [zettels.md](zettels.md) §2). Many
   literature notes yield no zettel; that is correct (the kasten is a connection layer, not a
   coverage replacement). Explicitly look for the richer kinds — synthesis across several
   notes, abstractions that future documents could attach to, inferences the evidence supports,
   tensions — not only one-to-one distilled claims. **Lead with the rich kinds:** before walking
   the notes for distilled claims, ask "what is the interesting / non-obvious thing this document
   lets me say?" **Treat producing at least one non-distilled zettel per document of substance as
   a target.** If the material genuinely supports none, that is allowed — but it must be *noted in
   the session log* (step 5), because a distilled-only ingestion is the shallow-kasten warning
   sign ([zettels.md](zettels.md) §2) and should be a conscious finding, never a default an agent
   slides into under time pressure. Apply the **relevance bar** ([zettels.md](zettels.md) §2):
   reject obvious/incidental claims even when atomic, true, and sourced — they are noise.
   **Then run a coverage check:** list the source's central mechanisms/sections and confirm each
   is represented by ≥1 zettel. A central mechanism with zero zettels is a coverage gap to fill
   (a distilled zettel is fine for central-but-unexciting machinery) — distinct from
   deliberately skipping peripheral or obvious content. Record any gap you consciously leave.
   *Worked distinction:* "central machinery" means a load-bearing idea of the source (the
   Transformer's decoder — causal masking, the train-time/inference-time asymmetry — qualifies).
   It does **not** mean everything the paper spends a section on: the training recipe (optimizer,
   learning-rate warmup, dropout rate) is section-length but is operational detail, not a durably
   linkable claim — correctly left in the literature notes. The test is "would this matter beyond
   this paper?", not "how much space did the source give it?"
2. **Draft the zettels.** For each surviving candidate, run search-before-create (§3); on
   link / extend / create, write the zettel ([zettels.md](zettels.md) §6) with `## Sources`
   into its literature blocks and its **forward** links — the relationships *this* note
   asserts. Forward links may target pre-existing zettels or others being created in the same
   batch; same-batch zettels are first-class targets (this is what makes search-before-create
   meaningful on the first document, when the kasten is otherwise empty). Order within the batch
   does not affect link *completeness* — the sweep in step 4 supplies the other end — so process
   candidates in whatever order reads naturally (roughly general-before-specific is easiest).
3. **Link pass (the emphasis).** With drafts in hand, search each zettel for link targets
   beyond the obvious: tag-overlap grep, title grep, the brain's cluster observations (budget
   ~10 candidate reads per zettel; on a small early batch the whole pool is fair game). Add any
   further forward links. For each link, pick the relation on **both axes** (anchoring +
   logical relation, [links.md](links.md) §1) — do not default to `extends`; if most links are
   coming out `extends`, you are under-discriminating (a `qualifies`, `supports`, `generalizes`,
   or `exemplifies` is usually more accurate). Every link must pass the §4 quality bar in
   [links.md](links.md); *no link beats a forced link.*
4. **Bidirectionalization sweep.** Now that all of this document's zettels exist, walk every
   forward link written in steps 2–3 and **append its inverse** to the target note's `## Links`
   ([links.md](links.md) §1–2), justified from the target's side. This is a distinct sweep, run
   after drafting — not interleaved — precisely because when you draft zettel B you usually
   cannot yet append to a target A that is also being created this batch. **Procedure: first
   build the complete forward-link table** (every `source → relation → target` triple across all
   the document's zettels), *then* append inverses from that table — do not append while still
   reading/writing other zettels, or you will be appending against partially-updated files and
   lose track of edges. The sweep is where bidirectional materialization actually happens; after
   it, validity rule 4 (every link present at both ends, with the correct inverse label) holds.
   Watch the hierarchical pair: the inverse of `exemplifies` is `generalizes`, not `exemplified-by`
   ([links.md](links.md) §2).
5. **Bookkeeping.** Append any new aliases encountered to `concepts.md`; set the literature
   file's `status: distilled`; append an ingestion entry to the session log (documents, zettels
   created with their `kind:`, search-before-create decisions, rejected candidates with
   reasons, surprises, and — per step 1 — an explicit flag if the document produced only
   distilled zettels); note emerging clusters in the brain.

## 3. Search-before-create (Decision #10)

Before creating **any** new zettel:

1. **Canonicalize.** Extract the candidate's 2–5 concepts; map each through `concepts.md`
   (canonical names *and* aliases). A genuinely new concept → run concept search-before-create
   first ([concepts.md](concepts.md)).
2. **Title grep.** Grep `kasten/zettels/` filenames for each canonical term and its aliases.
3. **Tag grep.** Grep zettel frontmatter for the canonical tags; collect every zettel sharing
   ≥1 tag, ranked by overlap count.
4. **Decide** (read the top ≤10 candidates fully, then choose explicitly):
   - **link** — distinct claim, related: create new zettel with typed bidirectional link(s);
   - **extend** — same territory, new angle: create new zettel with `extends`;
   - **merge** — same claim, different phrasing: do *not* create; if the new phrasing is
     superior, log it for gardening to act on;
   - **create** — genuinely unconnected (rare after the first documents): create unlinked (the
     orphan audit is the safety net).

   Record the decision and a one-line rationale in the session log — every dedup judgment
   auditable.

Escalation (Decision #7/#10): if the validity script's near-duplicate candidates (or a gardening
audit) show grep-based search-before-create is missing semantically-same / lexically-different
duplicates, the disposable embedding index gets built.

## 4. Task-time capture (Decision #6)

During knowledge tasks, insights ("eurekas") are **never written directly into the kasten** —
that write-only, no-search, no-dedup path is exactly what rots wikis. They are appended to
`brain/inbox.md`:

```markdown
---
type: brain-inbox
---

- 2026-06-12 | candidate claim: ssm state size bounds recall the way kv-cache size does | context: answering Q3, comparing mamba-study to attention paper
```

The **consolidation pass** ([brain.md](brain.md)) drains the inbox: each item goes through full
search-before-create at a calm moment and becomes a zettel, a tier-2 brain note (if
agent-centric), or is discarded with a logged reason. The inbox is append-only between
consolidations; consolidation removes processed items. (Matches Luhmann: fleeting notes
captured immediately, processed into permanent notes later.)
