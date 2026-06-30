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

## Versioning

The kasten is a **git repository**, committed once per ingest and once per gardening pass — the
history is its audit trail and the substrate diff-driven gardening reads. See
[versioning.md](versioning.md). (`corpus/` stays gitignored.)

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
4. **Every link is materialized at both notes** (the relationship appears, with the correct
   *inverse* relation, in the target note too), and **each unordered pair of zettels carries
   exactly one relationship** (no duplicate or conflicting relations between the same two notes —
   see [links.md](links.md) §2–3, [ingestion.md](ingestion.md) §2 step 4).
5. No quotes outside literature notes.
6. Every **source** note line has a page anchor and a block ID; every **reader** note line is
   marked as such (a `> <tag>:` aside) and has a block ID (page anchor optional — present only
   when a span prompted it). See [literature-notes.md](literature-notes.md) §1–3.
7. Every structure note cites a `prompted-by:` observation.
8. Every zettel is self-contained (understandable without reading source or linked notes — see
   [zettels.md](zettels.md) §self-containment). *Judged by inspection, not mechanically checkable.*
9. `brain/core.md` ≤ 100 lines; no world-claims in any brain file (post-M5).

Rules 1–7 and 9 are mechanically checkable and form the basis of the **validity / health script**
(ROADMAP M2). Rule 8 is judged by inspection (no automated scoring — Decision #12).
