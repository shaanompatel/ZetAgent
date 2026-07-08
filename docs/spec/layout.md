# Spec — Repository layout & validity

## Layout

```
corpus/                     source documents (read-only, gitignored)
kasten/
  zettels/                  one file per zettel (atomic claim)
  literature/               one file per ingested document
  structure/                structure notes (MOCs), lazy
  concepts.md               the controlled concept vocabulary (single canonical file)
eval/                       the validity / health script and its outputs
```

## Versioning

The kasten is a **git repository**, committed once per ingest and once per gardening pass — the
history is its audit trail and the substrate diff-driven gardening reads. See
[versioning.md](versioning.md). (`corpus/` stays gitignored.)

## The `type:` discriminator

Every kasten markdown file carries a `type:` frontmatter field so any class of
file is enumerable with one grep:

`zettel | literature | structure | concepts`

## Validity checklist

A kasten state is valid iff:

1. Every zettel's `concepts:` tags all exist in `kasten/concepts.md`.
2. Every link line (either end) has a relation from [links.md](links.md) and a non-empty,
   specific justification.
3. **Every link is materialized at both notes** (the relationship appears, with the correct
   *inverse* relation, in the target note too), and **each unordered pair of zettels carries
   exactly one relationship** (no duplicate or conflicting relations between the same two notes —
   see [links.md](links.md) §2–3, [ingestion.md](ingestion.md) §1 step 3).
4. No quotes outside literature notes.
5. Every **source** note line has a page anchor and a block ID; every **reader** note line is
   marked as such (a `> <tag>:` aside) and has a block ID (page anchor optional — present only
   when a span prompted it). See [literature-notes.md](literature-notes.md) §1–3.
6. A structure note's `## Candidates` section contains no `[[wikilinks]]` — candidates are
   plain `- candidate: <slug> — …` bullets ([structure-notes.md](structure-notes.md)).
7. Every zettel is self-contained (understandable without reading source or linked notes — see
   [zettels.md](zettels.md) §self-containment). *Judged by inspection, not mechanically checkable.*

Rules 1–6 are mechanically checkable and form the basis of the **validity / health script**.
Rule 7 is judged by inspection.

**Sources are expected, not gated.** A corpus-derived zettel should carry ≥1 `## Sources`
block-reference into a literature note (the provenance chain), but a missing `## Sources`
section is not a validity failure — a task-time/eureka zettel legitimately has no corpus span.
The validity script reports sourceless zettels as a health signal for judgment in context; a
source reference that is *present but broken* is still a hard graph-integrity error.
