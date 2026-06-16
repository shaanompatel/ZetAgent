# Spec — Repository layout & validity

## Layout

```
corpus/                     source documents (read-only, gitignored)
kasten/
  zettels/                  one file per zettel (atomic claim)
  literature/               one file per ingested document
  structure/                structure notes (MOCs), lazy
  concepts.md               the controlled concept vocabulary (single canonical file)
brain/
  core.md                   tier 1 — always-in-context, ≤100 lines
  topics/                   tier 2 — agent-centric topic files, loaded on demand
  log/                      tier 3 — append-only session logs
  inbox.md                  task-time eureka capture, drained by consolidation
src/                        plugin implementation (built at the end — see ROADMAP M7)
eval/                       the validity / health script and its outputs
```

## The `type:` discriminator

Every kasten and brain markdown file carries a `type:` frontmatter field so any class of
file is enumerable with one grep:

`zettel | literature | structure | concepts | brain-core | brain-topic | brain-log | brain-inbox`

## Validity checklist

A kasten state is valid iff:

1. Every zettel has ≥1 `## Sources` block-reference into a literature note (provenance chain).
2. Every zettel's `concepts:` tags all exist in `kasten/concepts.md`.
3. Every link line (either end) has a relation from [links.md](links.md) and a non-empty,
   specific justification.
4. **Every link is materialized at both notes** (the relationship appears, with the inverse
   relation, in the target note too).
5. No quotes outside literature notes.
6. Every literature note line has a page anchor and a block ID.
7. Every structure note cites a `prompted-by:` observation.
8. Every zettel is self-contained (understandable without reading source or linked notes — see
   [zettels.md](zettels.md) §self-containment). *Judged by inspection, not mechanically checkable.*
9. `brain/core.md` ≤ 100 lines; no world-claims in any brain file (post-M4).

Rules 1–7 and 9 are mechanically checkable and form the basis of the **validity / health script**
(ROADMAP M2). Rule 8 is judged by inspection (no automated scoring — Decision #12).
