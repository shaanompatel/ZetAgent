# Spec — Ingestion, reading, search-before-create, task-time capture

## 1. Reading process

Reading a document — orient to a map, read region by region metabolizing each before advancing,
navigating non-linearly (reconcile back, verify forward, re-read) when the material calls for it,
then a recall sweep — is specified in its own file, [reading.md](reading.md). It produces the
literature notes ([literature-notes.md](literature-notes.md)): faithful source notes plus the
reader's own marked thinking. Large documents need no special windowing procedure; the same
navigation handles them (reading.md §6).

**Invariant:** no zettel exists before its literature notes do — every zettel traces to a
literature-note block ([zettels.md](zettels.md) §5–6). Pass 2 works *from* the literature notes
(reading, analyzing, and exploring them) and **may re-enter the source** to reread, clarify, or
search. Anything a source revisit turns up that becomes a zettel is first captured as a literature
note (append-only, next block ID), so the provenance chain always holds.

## 2. Two-pass ingestion

**Pass 1 — literature notes (engaged reading).** Read the document per §1, producing the
literature file: faithful source notes covering the document's substance, plus your own marked
reader notes (comments, questions, predictions, connections — [literature-notes.md](literature-notes.md)).
No kasten searches, no linking, no zettel-selection judgment yet — read thoughtfully and cover
what matters, not exhaustively.

**Pass 2 — zettels (distilled + synthesized).** With the literature file in hand — *read and
explore it*, and re-enter the source as needed to reread or clarify:

1. **Harvest candidate claims and questions.** Read and explore the literature notes — both the
   source notes and your own reader notes — and list the candidates worth keeping, judged for
   **durability and richness** ("will this matter beyond this paper? does it add a thought, or
   just compress a sentence?" — [zettels.md](zettels.md) §2). The candidates can be the author's
   ideas or your own (a reader note's question, prediction, or connection is often the seed of
   the richest zettels). Many literature notes yield no zettel; that is correct (the kasten is a
   connection layer, not a coverage replacement). **Lead with the rich kinds:** before walking
   the notes for distilled claims, ask "what is the interesting / non-obvious thing this document
   lets me say?" — synthesis across several notes, abstractions future documents could attach to,
   inferences the evidence supports, tensions, open questions. The non-distilled kinds are the
   high-value output and take critical thinking and curiosity; hunt for them, don't stumble into
   them. Apply the **relevance bar** ([zettels.md](zettels.md) §2): reject obvious/incidental
   claims even when atomic, true, and sourced — they are noise.

   **There is no quota — no minimum and no maximum.** The number of zettels follows the number of
   genuine insights, ideas, and questions the material raises: a rich document yields many, a thin
   one few. Do not manufacture zettels to hit a count, and do not cap them. (A document that
   produced *only* distilled zettels usually means you didn't engage critically — a prompt to look
   again, not a rule to log.) As a final pass, glance over the source's central mechanisms: if a
   load-bearing idea prompted *no* zettel, look again — did nothing about it seem worth saying? If
   there is genuinely no important point to make, leaving it in the literature notes is fine;
   coverage is a prompt, not a quota. *Worked distinction:* "central machinery" means a
   load-bearing idea of the source (the Transformer's decoder — causal masking, the
   train-time/inference-time asymmetry — qualifies); it does **not** mean everything the paper
   spends a section on (the training recipe — optimizer, warmup, dropout rate — is operational
   detail, correctly left in the literature notes). The test is "would this matter beyond this
   paper?", not "how much space did the source give it?"
2. **Draft the zettels.** For each surviving candidate, run search-before-create (§3); on
   link / extend / create, write the zettel ([zettels.md](zettels.md) §6) with `## Sources`
   into its literature blocks and its **forward-going** links — the relationships *this* note
   asserts. **"Forward-going" means an edge *this* note introduces, regardless of which relation
   label that edge carries** — the label follows the relationship, not the drafting direction, so
   it is fine and often correct to write what is technically an *inverse* label here (a note you
   are drafting can be `supported-by` or `qualified-by` an existing note when this note is the one
   asserting the edge). Do **not** force every forward link into a canonical-direction label; pick
   the label that is true, even if it is the inverse. (The sweep's skip-if-already-present rule in
   step 4 keeps an inverse-labelled forward link from duplicating.)
   Such links may target pre-existing zettels or others being created in the same
   batch; same-batch zettels are first-class targets (this is what makes search-before-create
   meaningful on the first document, when the kasten is otherwise empty). Order within the batch
   does not affect link *completeness* — the sweep in step 4 supplies the other end — so process
   candidates in whatever order reads naturally (roughly general-before-specific is easiest).
3. **Link pass (the emphasis).** With drafts in hand, search each zettel for link targets
   beyond the obvious: tag-overlap grep, title grep, and the neighborhoods of existing
   **structure notes / hub zettels** — the kasten's own navigation layer is the cluster substrate
   (not the brain; the brain does not track clusters). Budget ~10 candidate reads per zettel; on a
   small early batch the whole pool is fair game. Add any
   further forward links. For each link, pick the relation on **both axes** (anchoring +
   logical relation, [links.md](links.md) §1) — do not default to `extends`; if most links are
   coming out `extends`, you are under-discriminating (a `qualifies`, `supports`, `generalizes`,
   or `exemplifies` is usually more accurate). Every link must pass the §4 quality bar in
   [links.md](links.md); *no link beats a forced link.*
4. **Bidirectionalization sweep.** Now that all of this document's zettels exist, walk every
   forward link written in steps 2–3 and **materialize its inverse** at the target note's
   `## Links` ([links.md](links.md) §1–2), justified from the target's side. This is a distinct
   sweep, run after drafting — not interleaved — precisely because when you draft zettel B you
   usually cannot yet append to a target A that is also being created this batch. **Procedure:
   first build the complete forward-link table** (every `source → relation → target` triple across
   all the document's zettels), *then* reconcile inverses from that table — do not append while
   still reading/writing other zettels, or you will be appending against partially-updated files
   and lose track of edges.

   Four rules make this the step most prone to silent bugs survivable (each is a validity-script
   check — see the run that motivated them):
   - **Use the inverse label, never the same label.** For an asymmetric relation, the other end
     takes the *inverse* (`extends`→`extended-by`, `contextualizes`→`contextualized-by`,
     `exemplifies`→`generalizes`). Writing `extended-by` at *both* ends — or `contextualizes` at
     both ends — is the single most common sweep bug. Only `contradicts` and `parallels` are
     symmetric (same label both ends, [links.md](links.md) §2).
   - **Append the inverse only if it is not already present.** If the target already carries the
     correct inverse as its own forward link, the edge is complete — do not add a duplicate.
   - **One relationship per pair.** Each unordered pair of zettels carries at most one
     relationship. If you find two different relations between the same pair, one is stale —
     resolve to the single correct one.
   - **A correction touches both ends.** If you change a link's relation (e.g. you wrote
     `extended-by` but it should be `generalizes`), fix it at *both* notes and **delete the stale
     line** — a left-over old label is exactly the dup-relation bug above.

   After the sweep, validity rule 4 (every link present at both ends with the correct inverse, one
   relationship per pair) holds. Watch the hierarchical pair: the inverse of `exemplifies` is
   `generalizes`, not `exemplified-by` ([links.md](links.md) §2).
5. **Bookkeeping.** Append any new aliases encountered to `concepts.md`; set the literature
   file's `status: distilled`; append an ingestion entry to the session log (documents, zettels
   created with their `kind:`, search-before-create decisions, rejected candidates with reasons,
   surprises). **Do not record cluster observations in the brain** — clustering is a deterministic
   kasten-graph concern owned by gardening ([gardening.md](gardening.md)). The only structure-note
   touch ingestion may make is appending a **candidate line** (a plain `- candidate: <slug> — …`
   bullet, **never a `[[wikilink]]`**) to an existing MOC's `## Candidates (unreviewed)` section
   ([structure-notes.md](structure-notes.md)); it never creates or curates one.
6. **Commit.** Run the validator ([validity-script.md](validity-script.md)); it must pass. Then
   **commit the kasten** as a single `ingest: <doc-slug> (+…)` commit
   ([versioning.md](versioning.md)). An ingest that fails the validator is repaired before commit,
   so every committed state is valid.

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
