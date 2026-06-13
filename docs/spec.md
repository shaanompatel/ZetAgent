# Spec — Zettelkasten Knowledge Agent (v0.4)

Operational specification: file formats, naming, procedures, disciplines. The design
doc (`zettelkasten-knowledge-agent-design.md`) is authoritative on *why*; this spec is
authoritative on *how*. A conflict between them is a bug — surface it, don't diverge silently.

The spec is split into focused files (this is the index). Read in order on first pass:

| File | Covers |
|---|---|
| [spec/layout.md](spec/layout.md) | Repository layout; the `type:` frontmatter discriminator; validity checklist |
| [spec/zettels.md](spec/zettels.md) | **What a zettel is and what goes in one** — kinds, richness bar, self-containment, atomicity, immutability, format |
| [spec/literature-notes.md](spec/literature-notes.md) | Faithful per-document notes; high-recall extraction; anchors and block IDs |
| [spec/links.md](spec/links.md) | Typed, **bidirectional**, justified links; relations and their inverses; quality bar |
| [spec/concepts.md](spec/concepts.md) | The controlled concept vocabulary (`kasten/concepts.md`) and its hygiene |
| [spec/ingestion.md](spec/ingestion.md) | Multi-pass reading; two-pass ingestion; search-before-create; task-time capture |
| [spec/structure-notes.md](spec/structure-notes.md) | Lazy MOCs |
| [spec/brain.md](spec/brain.md) | Primary-brain tiers, consolidation, inbox |
| [spec/gardening.md](spec/gardening.md) | Scheduled maintenance duties |

## Version history

- **v0.4** (2026-06-12) — Fixes from an independent **cold-run validation** (a fresh agent
  ingested the same document following only the spec; artifacts in `docs/m1-roleplay-sonnet/`,
  analysis in `docs/m1-roleplay/findings.md` round 3). Made the pass-2 **bidirectionalization
  sweep** explicit (the "append inverse to A" step cannot be interleaved with drafting when A is
  also in the batch); downgraded dependency-order from a mandate to a convenience (the sweep
  guarantees link completeness regardless of order); added a **concept-vocabulary bootstrapping**
  rule (admit lazily on early documents); turned the richness bar into a soft **forcing
  function** (target ≥1 non-distilled zettel per document; log it when none); allowed multi-kind
  `kind:`.
- **v0.3** (2026-06-12) — Split into files. Major revisions from user review of the M1
  role-play: bidirectional links (Decision #5R), contradiction-materialization mechanism
  removed, zettel spec substantially deepened (kinds of zettel, richness bar, self-containment),
  literature-note extraction made high-recall, reading process made explicitly multi-pass.
- **v0.2** (2026-06-12) — Role-play revisions: dependency-ordered pass 2, no-forced-links rule,
  block-ID insertion semantics, concept admission bar.
- **v0.1** (2026-06-12) — Initial draft.

## One-paragraph orientation

The kasten is the sole home of world-knowledge, as a network of **atomic claims** (zettels)
in the agent's own words, each tracing through **literature notes** to a **document span**.
Compounding value lives in the **links** between zettels, not the zettels themselves, so the
hard disciplines all protect link and claim quality: every link is typed, justified, and
written at both ends; every new note is preceded by a search of what already exists; every
zettel must stand on its own and say something worth linking to. The primary **brain** holds
only agent-centric meta-knowledge (focus, observations, reasoning exhaust); any world-claim
that lands there is promoted into a zettel. Everything is plain markdown, Obsidian-compatible,
debuggable by reading files.
