# Zettelkasten Knowledge Agent — Design Brief

A design document for an LLM knowledge agent that builds, maintains, and works from its own zettelkasten.

---

## 1. Problem Statement

The goal is an LLM knowledge agent: an agent that ingests a large corpus of documents, draws insights, and performs knowledge work on top of what it has learned. The defining requirement is that its knowledge should **compound** — grow richer, more connected, and more useful as more material is ingested.

Existing approaches fall short of this:

**RAG.** Retrieval-augmented systems are effective at extracting factual content from a corpus, but they do not *curate* knowledge. There is no synthesis, no connection-making, and nothing that accumulates — retrieval quality at document 1,000 is the same as at document 10. RAG is a retrieval trick, not a knowledge structure.

**LLM wikis (Karpathy).** The agent constructs an entire Wikipedia over the ingested content — e.g., a corpus on AI yields an *LLMs* page linking to an *Anthropic* page linking to a *Sonnet* page. This is meaningfully closer to a knowledge base than RAG. But hands-on testing surfaced consistent quality problems: missing and hallucinated links, redundant pages, stub pages, and general degradation as the wiki grows.

The diagnosis: the **unit of knowledge is wrong**. Wiki pages are *summaries of topics*, which forces the agent into constant boundary disputes (does this claim belong on the LLM page or the Anthropic page? merge or split?) and an ever-growing maintenance burden of editing old pages, restructuring, and re-linking. Wikis are fundamentally static artifacts optimized for human navigation, not for continuous growth. A knowledge agent needs a structure designed for compounding.

## 2. Why Zettelkasten

The zettelkasten, invented by Niklas Luhmann, is a note-taking system built around **zettels**: atomic, self-written ideas — never raw quotes from source material — linked together into a network. Luhmann credited the system for his extraordinary output (roughly two high-quality publications per year) and for the creativity that emerged from connections within it.

Properties that make it a better fit than a wiki:

- **The unit is a claim, not a topic.** Claims have natural boundaries; topics don't. This dissolves the merge/split/redundancy pathology of wikis at the structural level.
- **Designed for growth.** The system is explicitly built to become *more* powerful as more material is ingested — insight emerges from the accumulating link structure.
- **Populated during work, not just ingestion.** Luhmann added zettels while writing, when a thought or eureka struck. The agent should do the same: the kasten grows during task execution, not only during reading.

Many variants exist (Luhmann's original, Ahrens' popularization, others). The system specified here deliberately pulls from multiple variants and adapts them for an LLM agent rather than adopting any single one wholesale (see §5).

## 3. Project Vision

Build the agent as a **plugin for a powerful harness (Claude Code)**. Workflow:

1. Start the agent in a directory of source files (e.g., PDFs).
2. Ask it to ingest documents one at a time, building up the zettelkasten.
3. Use the agent for knowledge tasks, during which it **queries, navigates, and updates** the kasten.

Core requirements:

- **Quality linking is the central emphasis.** The links, not the notes, are where compounding value lives.
- **Obsidian compatibility.** Plain markdown, wikilinks, standard frontmatter — the kasten should open cleanly as an Obsidian vault.
- **Symmetric competence.** The agent must be equally good at *building* the kasten and at *using* it. A beautifully built kasten the agent can't traverse is worthless, and vice versa.
- Token efficiency is not a primary concern, but design decisions should remain reasonable.

## 4. Architecture: Two-Layer Memory

### 4.1 Rationale

Research into concept mapping (Nesbit & Adesope, 2006, a meta-analysis of learning with concept and knowledge maps) found that people who both built *and* used their knowledge maps outperformed those merely handed one — the generation effect. This motivated framing zettelkasten construction as an **exercise** whose byproducts are valuable, and adding a **primary brain** memory layer alongside the kasten.

**Important caveat:** the generation effect is a finding about *human* learners and does not transfer to LLMs as evidence — the agent has no weights updated by the "exercise." The two-layer design survives on purely mechanical grounds instead: writing zettels forces compression, elaboration, and explicit connection-finding, and the *reasoning exhaust* of that process (observations, candidate links considered and rejected, scoping decisions, cross-domain hunches) is genuinely valuable context that would otherwise be discarded after each ingestion. The honest framing of the primary brain: **capture the reasoning exhaust of kasten construction and task work.**

### 4.2 Division of Labor

The two layers must not be redundant. The dividing rule for the initial build (**Option A** — strict separation; see §8 for the planned evolution):

- **Primary brain = agent-centric.** Observations about focus and the user ("the user is especially interested in X"), construction insights ("the linking sweep keeps confusing `exemplifies`/`generalizes`"; "this paper's term X collides with our concept Y"), higher-level cross-domain hunches ("language and protein design have parallels"). (Topical cluster detection is *not* a brain duty — it is a deterministic kasten-graph concern owned by gardening; see §5.3.)
- **Zettelkasten = idea-centric.** Atomic claims about the world ("attention replaced recurrence because Z"). The kasten is the sole home of world-knowledge.
- **Promotion rule (strict).** If a primary-brain item is really a claim about the world, it gets promoted into a zettel; the brain keeps only a pointer.

A consequence accepted for now: under strict separation the brain is a pure meta-layer (a librarian with the catalog but no books), so a brain-only agent is *navigationally* competent, not knowledgeably competent — every substantive query must route through kasten traversal. This deliberately defers the original "competent with only the primary brain" requirement; it is restored by Option B in §8. The upside is experimental honesty: with traversal as the only path to knowledge, every kasten weakness is felt immediately, making Option A the right instrument for testing the project's central hypothesis (§6.1).

### 4.3 Primary Brain Implementation

**Decision: custom, file-based, markdown-first** — not an off-the-shelf memory service (Mem0, GBrain) and not a vector DB as the primary store. Three reasons:

1. **Harness fit.** Claude Code's strength is natively reading, grepping, and editing files. An external memory service reintroduces an opaque retrieval layer — exactly the RAG failure mode being escaped.
2. **Inspectability.** During development, the brain must be human-readable and debuggable. Markdown wins decisively.
3. **Durability.** Embeddings age and lock in a model; files don't. If semantic search is needed later, embeddings are a disposable *index over* the files, never the source of truth.

Three-tier structure:

- **Tier 1 — Core file.** Small, always-in-context (CLAUDE.md-style): current focus, user preferences, active threads. Hard cap: **~100 lines**. Eviction rule: during consolidation, oldest-untouched entries are demoted to tier-2 topic files (never silently deleted) until the cap holds.
- **Tier 2 — Topic/area memory files.** Loaded on demand.
- **Tier 3 — Session log.** Append-only record of each session's observations.

A periodic **consolidation pass** distills tier 3 into tiers 1–2, enforces the size cap, and applies the promotion rule (§4.2). Consolidation is where brain/kasten redundancy is prevented.

## 5. Zettelkasten Specification

Overall approach: **Ahrens' note taxonomy + Luhmann's linking discipline, minus Folgezettel numbering**, plus agent-specific disciplines.

### 5.1 Note Types (Ahrens, mapped to the architecture)

| Note type | Role in this system |
|---|---|
| Fleeting notes | Primary-brain entries (§4) |
| Literature notes | Per-document artifacts in `literature/`: an engaged reader's notes — faithful **source notes** (with anchors and page references) plus the reader's own **marked thoughts** (comments, questions, predictions, connections). *(Update 2026-06-18, Decision #14: originally faithful-only; reader thoughts are now welcomed in this layer, clearly marked, so corpus-fact stays distinguishable from agent voice — see spec/literature-notes.md.)* |
| Permanent notes | The zettels proper: agent's own words, source-cited, quote-free |

The literature-note layer is retained as a distinct intermediate for two agent-specific reasons:

- **Provenance.** Every zettel traces to literature notes, which trace to a document span — the structural defense against hallucinated content.
- **Two-pass ingestion.** Read and capture (pass 1), then distill and synthesize (pass 2), instead of asking the model to do both simultaneously. *(Update 2026-06-18, Decision #14: pass 1 is engaged reading — faithful source notes plus the reader's marked thoughts — not pure extraction; and pass 2 may re-enter the source, not only the literature notes. The provenance chain is unchanged: every zettel still traces to a literature-note block to a document span.)*

### 5.2 Linking: Typed and Justified

Folgezettel (Luhmann's 21/3a7 branching IDs) was a workaround for paper's lack of hyperlinks — ceremony in Obsidian. But it encoded something real ("this thought continues/branches from that one"), so it is preserved as **typed links**:

- Every link carries a **relation** chosen on two axes: *anchoring* (the subsumption-theory triad — derivative / correlative / superordinate: where the note attaches) and *logical relation* (what it does to the target). The relation label is the fine-grained logical one — `exemplifies`/`generalizes` (the hierarchical pair), `extends`, `supports`, `qualifies`, `contradicts`, `contextualizes`, `parallels`, `prerequisite` — grouped by anchoring so both axes are visible at choice time. The original five-relation set proved an `extends` monoculture in testing; the expanded vocabulary (spec/links.md, ROADMAP Decision #11) is the countermeasure. The defining discipline: **never default to `extends`** — the more specific relation is almost always the true one.
- Every link carries a **one-sentence prose justification**, e.g. `[[attention-is-content-addressing]] — extends this by ...`

This is the direct countermeasure to the link-quality problem: bare wikilinks are cheap for an LLM to hallucinate; links that must articulate *why* are self-auditing. The justification text also pays for itself again at traversal time.

Three refinements (from external review):

- **Directionality.** Links are **bidirectional and materialized at both notes**: linking a new note B to an existing note A writes the relationship into B *and* records its inverse in A, each end carrying its own one-sentence justification phrased from that note's perspective. The requirement to justify the link *from A's side too* is the honesty check — a link you cannot justify from both ends is not a real link. This accepts a bounded maintenance cost (appending one inverse-link line to A) in exchange for backlinks living in the files themselves, visible in Obsidian and to a cold reader without traversal-time reconstruction. The cost stays bounded because the edit to A is append-only to its link list and never alters A's claim. (This revises the original one-way design — see ROADMAP Decision #5R — after review judged materialized, mutually-justified backlinks worth the bounded edit. There is no separate contradiction-backlink mechanism: `contradicts` is simply a symmetric bidirectional link like any other.)
- **`parallels` discipline.** It is the loosest relation and the natural dumping ground for lazy links. Rule: a `parallels` justification must name the **shared structure**, not just the resemblance. Its base rate across the kasten is tracked as a health signal (see §7).
- **Controlled `concepts:` vocabulary.** Each zettel's frontmatter tags it with concepts drawn from a single canonical `concepts.md`. This lets plain grep catch most semantically-same/lexically-different duplicates ("soft dictionary lookup" vs. "content-addressing" share a concept tag even when they share no words). The vocabulary is itself subject to search-before-create and gardening — concept tags rot exactly like zettels do, and a vocabulary that isn't in one canonical file isn't controlled.

### 5.3 Structure Notes (MOCs)

Structure notes serve as the navigation layer — but they are **lazy**: created only after a cluster has demonstrably formed in the kasten, never preemptively. Preemptive hubs are the road back to wiki-land.

> **Amended 2026-06-30 (ROADMAP Decision #17).** Cluster detection and structure-note creation are a **deterministic kasten-graph concern owned by gardening**, *not* the brain. The original wording ("created only when the primary brain has observed a cluster forming") coupled the kasten's navigation layer to agent-centric meta-knowledge; in practice that trigger had no machinery and produced a structure note with faked, self-cited provenance (M3 finding B6). The brain neither finds clusters nor triggers MOCs. The "lazy / non-preemptive" property is preserved by gardening (which runs after many ingestions), and `prompted-by:` now cites a recomputable graph signal. See spec `structure-notes.md` / `gardening.md`.

### 5.4 Agent Disciplines

Two practices humans do implicitly that an agent will skip unless forced:

1. **Search-before-create.** Before writing any new zettel: query existing zettels, then explicitly decide link / extend / merge vs. create-new.
2. **Scheduled gardening.** Periodic maintenance pass: orphan detection, near-duplicate merge, link audit, `concepts.md` vocabulary hygiene, contradiction-backlink materialization (§5.2).

A third, for task time: **eureka notes go to a brain-side inbox, never directly into the kasten.** Insights captured under task pressure are exactly the write-only workflow that caused wiki rot — no search, no dedup, no link discipline. Instead they are captured cheaply in the brain's tier-3 inbox and **promoted to zettels through the consolidation pass**, where search-before-create applies at a calm moment. (This also matches Luhmann's own practice: fleeting notes captured immediately, processed into permanent notes later.) This is an M1 spec decision because it adds a duty to consolidation.

The observed wiki failure modes — stubs, redundancy, missing links — are all consequences of write-only workflows. These two disciplines exist to break that pattern.

## 6. Risks and Open Questions

Stated honestly, since the project should be held loosely as "zettelkasten is the answer" and tightly as "what knowledge structure lets agent knowledge compound?"

1. **The value may be human-specific in a deep way.** Luhmann needed externalized, pre-linked thought because human working memory is tiny. An LLM with a 200k context window can synthesize across ten papers directly. The **central hypothesis** of the project: there is a corpus scale (past context limits, where cross-document connections are non-obvious) at which the kasten beats "relevant raw documents in context" and strong RAG baselines on synthesis tasks. This is empirical and must be tested, not assumed. For small corpora, the kasten may be elaborate ceremony. **The kasten's economic bet is amortized synthesis**: heavy ingestion-time compute buys connections that query-time retrieval *structurally cannot find* — the question gives no handle on which documents to co-retrieve, so the link had to be made when both documents were in view. Corollary stated honestly: amortization only pays on corpora queried many times; for read-once/query-once use, RAG wins on total compute almost by definition. Evaluation therefore reports cost-per-query alongside quality. *(Update 2026-06-16 — Decision #12: the rigorous evaluation that would measure this claim — RAG/long-context/agentic-RAG baselines, the compounding curve, cost-per-query — was dropped. The hypothesis stands as the project's motivation, but quality is now assessed by inspection plus a deterministic validity/health script, not a baseline bake-off. See ROADMAP.)*
2. **Distillation loses information.** Every zettel is a compression decision made before future questions are known. Since raw documents remain cheap for an agent to re-read, the kasten's unique value is **links and cross-document insight, not factual coverage** — it is a connection-and-navigation layer over sources, not a replacement for them. (This is a second argument for the literature-note/provenance layer.)
3. **Quality at scale is unproven.** Some wiki degradation (hallucinated links, lazy near-duplicates) comes from the model, not the format, and will follow the project. The mitigations in §5.2 and §5.4 are the right ideas; whether they hold at ~5,000 zettels is unknown. The worst outcome is a kasten that *looks* impressive but is subtly unreliable — worse than RAG, which at least cites verifiable spans. The provenance chain's first link — literature notes — is itself unchecked LLM output unless verified; faithfulness of a note to its cited span is verified by inspection of sampled notes (the automated anchor-verification metric originally planned for §7 was dropped — Decision #12; the validity script still checks that anchors and block IDs are present and that block-refs resolve).
4. **Dedup at scale** (decide before writing the spec). Search-before-create works while the kasten is greppable in a few calls — but the hard case (semantically-same, lexically-different claims) appears at *tens* of documents, not thousands. Mitigation order: (a) the title-naming convention, the most load-bearing piece of the M1 spec; (b) the controlled `concepts:` vocabulary (§5.2), which lets grep catch lexically-divergent duplicates; (c) a **pre-committed trigger** for the embedding index (§8.2): if a gardening audit (or the validity script's tag-overlap near-duplicate candidates) shows grep-based dedup is missing semantically-same / lexically-different duplicates, the index gets built — no re-litigating.

## 7. Development Plan

> **Update 2026-06-16 — the live plan is `ROADMAP.md`, which supersedes the specifics below.** Two decisions changed it: (#13) **spec-first, plugin-at-the-end** — the full spec (ingestion → upkeep → usage) is written and stress-tested via subagent role-play, and packaged into a plugin only as the final milestone (now M7); and (#12) **the evaluation harness was dropped** — no compounding curve, no RAG/long-context/agentic-RAG baselines, no cost-per-query, no LLM-as-judge. In its place: a **deterministic validity/health script** plus quality-by-inspection. The milestone list and harness subsection below are kept as the original rationale; read them as history, not the current plan.

Milestones, with testing throughout — even seemingly small behaviors (e.g., how the agent actually reads through a document) are worth nailing deliberately.

1. **Written spec.** File formats, frontmatter schema, link types, folder layout. Validate by *manually* role-playing the ingestion of one document before writing any code.
2. **Single-document ingestion + evaluation harness.** Pipeline: read → literature notes → zettels → link pass, run on a corpus known well enough to judge quality directly. Build the evaluation harness *now*, not at the end (see below) — the most likely bad outcome is not failure but spending months without learning whether this beats the simple thing.
3. **Multi-document ingestion.** Stresses dedup and search-before-create. The hardest milestone; the bulk of the testing budget belongs here.
4. **Primary brain + consolidation.**
5. **Task-time usage.** Traversal strategies; updating the kasten mid-task.
6. **Gardening.**

**Evaluation harness (defined at milestone 2) — SUPERSEDED (Decision #12; retained as original rationale):**

- **Compounding curve — the headline metric.** A fixed synthesis-question set, re-run every N documents ingested, plotting answer quality as a function of corpus size for both the kasten and the RAG baseline. The kasten's defining claim (§1) is that its *slope* is better, not its snapshot. Companion metric: ingestion quality at document 15 vs. document 2 (link precision, dup rate on new notes) — the early-warning system for wiki-style degradation.
- Link precision against human judgment on a sample, partially automated via provenance anchors (below).
- Near-duplicate rate (also the trigger metric for the embedding index, §6.4).
- **Anchor-to-span verification.** Sampled literature notes are checked against their cited source spans — span exists, span supports the note (mechanical check plus LLM-judge for faithfulness). This closes the unchecked first link of the provenance chain (§6.3) and lets the link-precision audit scale beyond human-only review.
- **Health signals:** `parallels` base rate across the kasten (§5.2); orphan rate; brain tier-1 size.
- End-to-end question sets answered using only kasten traversal — including **synthesis questions whose answers span multiple documents** and therefore live in the links, not in any single note. Question sets are written *before* ingestion (pre-registration).
- Baselines: long-context stuffing, a competent RAG setup, and **agentic RAG with a query-time compute budget matched to the kasten's query-time cost** — the fair-skeptic baseline that isolates the amortized-synthesis claim (§6.1) from a raw compute advantage. Cost-per-query is reported for all conditions. Beating these on synthesis is the project's success criterion.

## 8. Future Changes

### 8.1 Option B: Gist Layer in the Primary Brain

The planned evolution of the memory architecture, deferred until the kasten has been validated on its own (post milestone 3). *(The original gating — "after kasten-only evaluations are in hand" — and the kasten-only-ablation point below assumed the evaluation harness dropped in Decision #12. If Option B is ever taken up, validation will be by inspection plus the validity/health script instead.)*

**What it is.** Relax the strict promotion rule of §4.2: the brain's tier 2 may additionally hold **knowledge gists** — distilled per-topic/per-cluster overviews of the corpus, written at a coarser granularity than any zettel, always with pointers down into the kasten. The amended rule: *atomic claims live in the kasten; the brain may keep summaries coarser than any zettel.* Redundancy becomes hierarchical (10,000-foot view above, ground truth below) rather than duplicative.

**Why add it.**

- Restores the original standalone-competence requirement: a brain-only agent can answer most questions at textbook-summary depth.
- Stratifies queries: shallow questions answered from gists in one or two file reads; deep questions descend via gist pointers into the kasten, starting traversal oriented rather than cold.
- Graceful degradation: if traversal fails (bad links, missed dedup), the agent degrades to "decent answer, shallow sourcing" instead of "no answer" — cheap insurance against the §6.3 worst case.
- Cross-checking: a gist that disagrees with the zettels beneath it is a detectable rot signal; under Option A there is nothing to disagree with.

**Costs and risks.**

- **Staleness is the characteristic failure.** Gists are cached summaries of kasten regions; a stale gist fails *quietly* — fluent, plausible, wrong, unsourced.
- Consolidation inherits a synchronization duty: refreshing gists against the current kasten state.
- Gists can mask kasten weaknesses (the agent answers from overviews while link structure degrades). Evaluation must therefore include **kasten-only ablations** (gist access forbidden) to keep attributing answer quality to the right layer.

**Synchronization mechanism (the whole subsystem, by design small):** each gist file carries a `summarizes:` frontmatter field declaring the zettels/clusters it covers; ingestion that touches a covered cluster marks dependent gists dirty; the consolidation pass re-renders dirty gists. Dependency direction is strictly one-way — the kasten is always ground truth, gists are always regenerable.

**Migration is cheap in both directions.** A→B: gists are derivable from the kasten, so the entire layer can be generated retroactively in one batch job. B→A: delete the gists. This is why the decision is sequenced rather than agonized over.

**Substrate is unchanged.** Option B remains markdown-only. The gist layer scales with topic count (~40–80 small files at 200 documents), well within file-based comfort; the synchronization problem is metadata-in-files, which an external memory service would make harder by splitting ground truth (files) from derived data (API). Graduation to an MCP memory system (GBrain/Mem0-class) is justified only by one of three triggers: (1) genuine need for semantic search over the brain itself — though this should first be read as a symptom of failed consolidation; (2) multi-agent/multi-user concurrency; (3) brain growth past what disciplined files handle, which would mean size caps and gardening had already broken. None are currently on the roadmap.

### 8.2 Other Deferred Items

- **Embedding index over the kasten** for semantic dedup once grep-based search-before-create starts missing near-duplicates (likely at thousands of zettels). Always a disposable index over the files, never the source of truth (§4.3, §6.4).
