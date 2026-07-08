# Zettelkasten Knowledge Agent — Design Brief

A design document for an LLM knowledge agent that builds, maintains, and works from its own zettelkasten.
This provides only a high level picture. See the real spec for more details. 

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
- **Populated during work, not just ingestion.** Luhmann added zettels while writing, when a thought or eureka struck. At some point, the agent should be able to do the same: the kasten grows during task execution, not only during reading (our initial focus is on reading, though)

Many variants exist (Luhmann's original, Ahrens' popularization, others). The system specified here deliberately pulls from multiple variants and adapts them for an LLM agent rather than adopting any single one wholesale (see §4).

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


## 4. Zettelkasten Specification

**Zettelkasten = idea-centric.** Atomic claims about the world ("attention replaced recurrence because Z"). The kasten is the sole home of world-knowledge.

Overall approach: **Ahrens' note taxonomy + Luhmann's linking discipline, minus Folgezettel numbering**, plus agent-specific disciplines.

### 4.1 Note Types (Ahrens, mapped to the architecture)

| Note type | Role in this system |
|---|---|
| Literature notes | Per-document artifacts in `literature/`: an engaged reader's notes — faithful **source notes** (with anchors and page references) plus the reader's own **marked thoughts** (comments, questions, predictions, connections). |
| Permanent notes | The zettels proper: agent's own words, source-cited, quote-free |

The literature-note layer is retained as a distinct intermediate for two agent-specific reasons:

- **Provenance.** Every zettel traces to literature notes, which trace to a document span — the structural defense against hallucinated content.
- **Two-pass ingestion.** Read and capture (pass 1), then distill and synthesize (pass 2), instead of asking the model to do both simultaneously.

### 4.2 Linking: Typed and Justified

Folgezettel (Luhmann's 21/3a7 branching IDs) was a workaround for paper's lack of hyperlinks — ceremony in Obsidian. But it encoded something real ("this thought continues/branches from that one"), so it is preserved as **typed links**:

- Every link carries a **relation** chosen on two axes: *anchoring* (the subsumption-theory triad — derivative / correlative / superordinate: where the note attaches) and *logical relation* (what it does to the target). The relation label is the fine-grained logical one — `exemplifies`/`generalizes` (the hierarchical pair), `extends`, `supports`, `qualifies`, `contradicts`, `contextualizes`, `parallels`, `prerequisite` — grouped by anchoring so both axes are visible at choice time. 
- Every link carries a **one-sentence prose justification**, e.g. `[[attention-is-content-addressing]] — extends this by ...`

This is the direct countermeasure to the link-quality problem: bare wikilinks are cheap for an LLM to hallucinate; links that must articulate *why* are self-auditing. The justification text also pays for itself again at traversal time.

### 4.3 Structure Notes (MOCs) and Concept Tags

Zettelkastens are routinely scaled to thousands or even tens-of-thousands of zettels. At scale, it is important the zettelkasten remains navigable and organized,
both to facilitate future updates to the system and for downstream usage in knowledge work. Two major artifacts that make this possible are **structure notes** and **concept tags**.

- Structure notes are like "meta-notes" whose only purpose is to link to a bunch of other zettels over some shared topic. It now becomes possible to see a list of all zettels (across many sources) related to some higher-level discussion. 
- Concept tags are words/phrases added to the frontmatter of zettels to reflect what the content is about. Concept tags are drawn from and written to a centralized
concept list. Now, we can see all zettels relating to any topic in the concept list.

### 4.4 Keeping Things Clean

As the number of notes scales into the thousands or tens of thousands, it is easy for things to get messy. It is therefore necessary to adopt strict
practices and housekeeping routines. 

1. **Search-before-create.** Before writing a new zettel, check the existing zettels — the point is simply to avoid redundancy and duplication as the kasten scales.
2. **Scheduled gardening.** Periodic maintenance pass: orphan detection, near-duplicate merge, link audit, `concepts.md` vocabulary hygiene, structure-note upkeep.
