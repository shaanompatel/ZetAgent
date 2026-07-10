# Spec — Structure notes (MOCs)

Structure notes are the navigation layer (Maps of Content). They are **lazy**: created only
after a cluster has demonstrably formed in the kasten, especially across multiple source
documents. A structure note records that a topic *emerged*; it never declares a topic in advance.

They are also where **topical co-membership lives**. Zettels that share something important are
gathered here with a stated role. Members of the same structure note may or may not be densely
linked with one another — co-membership is a curatorial judgment, not a graph property.

## What structure notes are not

- **Not tags.** Tags are cheap, automatic co-membership. Structure notes are expensive, curated
  co-membership with an explanation of why each member is there.
- **Not claims.** A structure note asserts nothing about the world; it organizes. This is why the
  typed-link vocabulary does not apply here — members carry role descriptions, not relations.
- **Not content.** If you find yourself writing synthesis or argument inside a structure note,
  that thinking belongs in a new zettel, which the structure note may then link.
- **Not a coverage requirement.** Most zettels will belong to no structure note, and many will
  belong to more than one. Both states are normal. Never force membership.

## Format

Structure notes are minimal by design, to make reading and navigation fast.

```markdown
---
type: structure
created: 2026-06-20
reviewed: 2026-07-04
---

# Recurrence vs. attention tradeoffs

One paragraph: what this cluster is about, and (optionally) what is out of scope.

- [[attention-removes-the-sequential-bottleneck-of-recurrence]] — the parallelism axis: entry point.
- [[self-attention-connects-all-positions-in-constant-hops]] — the path-length axis.
- [[attention-cost-scales-quadratically-with-sequence-length]] — the cost the trade pays.

## Candidates (unreviewed)
- candidate: some-new-zettel-an-ingest-thinks-belongs — brief reasoning why (src: ingest-0142)
```

### Frontmatter

- `type: structure` — distinguishes it from zettels for tooling and for agents scanning the kasten.
- `created` — set once at creation.
- `reviewed` — updated by gardening on every pass that touches this note. Lets gardening
  prioritize stale notes and lets any agent judge how current the map is.

### Title and filename

The title is a **topic phrase**, not a claim. Zettel titles are assertions
(`attention-removes-the-sequential-bottleneck-of-recurrence`); structure note titles name the
tension, question, or theme that ties the members together
(`recurrence-vs-attention-tradeoffs`). Prefer titles that encode *why the cluster is
interesting* ("X vs. Y tradeoffs", "failure modes of X", "what makes X hard") over bare subject
labels ("attention"), which drift into dumping grounds.

### The intro paragraph

One paragraph stating the central idea and the scope. Two requirements:

- **Durable.** Written so it still holds as members are added. Describe the shape of the topic,
  not the current member list ("this note collects the tradeoffs between…" not "these three
  notes show…").
- **Exclusionary when useful.** A sentence about what does *not* belong here is often the most
  valuable line in the note, both for future gardening passes and for adjacent structure notes.

Writing this paragraph is a forcing function at creation time: if a durable paragraph cannot be
written, the cluster is not ready to be a structure note.

### Curated members

- Each curated link carries a one-line **role description** — what part this zettel plays in the
  cluster. Roles, not relations, and not restatements of the zettel title. Good roles read like
  stage directions: "entry point", "the cost side of the trade", "the strongest counterexample",
  "historical origin of the framing".
  - Bad: `[[attention-cost-scales-quadratically]] — attention cost scales quadratically.`
  - Good: `[[attention-cost-scales-quadratically]] — the price paid for the parallelism above.`
- **Order pedagogically, not chronologically or alphabetically.** The list should read as a
  suggested traversal: entry point first, then the main axes, then edges and counterpoints.
- Once a note exceeds ~10 members, introduce `##` subsections, each a mini-arc with the same
  ordering discipline. Subsections are also the incubator for splits (see Lifecycle).
- Structure notes may link other structure notes as members, with role lines, once hierarchy
  starts to emerge.

### Candidates section

`## Candidates (unreviewed)` is the only part of a structure note that ingestion may touch.

- **Append-only by ingestion.** One line per candidate:
  `- candidate: <zettel-slug> — <one-line reason> (src: <ingest id>)`.
  The provenance tag lets gardening weigh a candidate and trace disagreements.
- **No `[[ ]]` on candidates.** This is deliberate: wiki-links are real graph edges, and
  candidates have not earned an edge yet. The curated map must never contain links no gardener
  approved.
- **Emptied by gardening.** Every candidate is resolved on the next gardening pass: promoted to
  a curated member with a role line, or removed. Candidates do not accumulate across passes —
  an unresolvable candidate is a rejection, though rejections should be logged (see Discovery),
  because repeated rejections sharing a theme are a creation signal.

## Ownership: structure notes are a gardening artifact

Creation and curation belong to **[gardening](gardening.md)**, the one sanctioned editor of the
curated map. This is a deliberate decoupling:

- **Not an ingesting agent's in-the-moment judgment.** Curating a structure note requires
  looking at the kasten both broadly (does this topic already exist? does it overlap another
  hub?) and narrowly (does this specific zettel earn a role line?). A single ingest seeing its
  own document is not operating at the right scope.
- **Ingestion's full set of permissions:** it may append candidate lines to existing structure
  notes. That is all. It may not create structure notes, add curated members, edit role lines,
  reorder, or delete.
- Proposals for *new* structure notes are not made by ingestion at all — new topics are detected
  by gardening from signals (below). This keeps ingestion simple and keeps topic invention where
  the broad view lives.

## Discovery: how gardening finds new-note opportunities

Gardening should scan for these signals each run. None alone mandates creation; they nominate
topics for the creation gate below.

- **Tag co-occurrence.** A set of ~5+ zettels sharing the same tag or tag pair, especially when
  no structure note covers that intersection.
- **Link density.** A tightly connected subgraph of zettels (a near-clique) that no structure
  note maps.
- **Candidate pressure.** A structure note receiving many candidates that only loosely fit, or a
  rejection log where several rejected candidates share a theme — both suggest an adjacent topic
  trying to be born.
- **Cross-source convergence.** Zettels from independent documents arriving at the same theme.
  This is the strongest signal: it distinguishes an emergent topic in the kasten from the mere
  outline of one document.

## Creating structure notes

This is the most critical and most restrictive judgment in the system. Creation is rare by
design. A nominated topic must pass **all** of these gates:

1. **Mass.** There are roughly **5–7+ zettels** that would appear as curated members on day
   one, each earning a distinct role line. Fewer: wait. A hub of three links navigates nothing.
2. **Cross-source.** Members come from **at least two or three independent source documents**.
   A cluster drawn from one document is that document's table of contents, not an emergent
   topic — do not create it.
3. **The opening test.** You can name a concrete question or need that would make someone open
   this note. If the honest answer is "browsing", the topic is not useful yet.
4. **Durability.** Future ingests will plausibly add members. Too broad ("machine learning")
   and it becomes a dumping ground; too narrow and it is frozen at its founding membership.
   Aim for topics where you can imagine the *next five* members without knowing what they are.
5. **Non-duplication.** No existing structure note covers a majority of the would-be members.
   If one does, extend or split that note instead (see below).

Creation procedure: write the intro paragraph first (forcing function), then the curated list in
pedagogical order with role lines, then set frontmatter. If the paragraph or any role line is a
struggle, stop — that difficulty is information.

## Appending to an existing structure note

Maintenance is as important as creation: a stale map misleads. When gardening resolves
candidates or considers new members, apply these tests:

- **Fit is literal, not creative.** Structure-note membership is far less abstract than
  zettel-to-zettel linking. If the match requires a clever argument, it is not a match. The
  imaginative connections belong in the zettel graph itself.
- **The role-line test.** If you cannot write a role line that is distinct from every existing
  member's role, the zettel either duplicates a member's function or does not belong. This is
  the operational form of "does it make the note better or dilute it" — a member with no
  distinct role is dilution by definition.
- **Reader usefulness.** Someone who opened this note for its stated purpose finds this link
  relevant, not merely thematically adjacent.
- **Placement.** A promoted member is inserted where it belongs in the traversal order (or into
  the right subsection), never blindly appended to the bottom.

## New note vs. appending: the boundary

**Default to appending.** Creation is the exception. Two legitimate paths to a new note:

- **Create-by-split.** A subsection of an existing structure note reaches its own critical mass
  (~5–7 members around a visibly tighter idea). Promote the subsection to its own structure
  note; in the parent, replace it with a single member link and a role line. This is the most
  common and safest way new structure notes are born — the cluster proved itself inside an
  existing hub first.
- **Create-fresh.** Discovery signals nominate a topic that fits inside no existing note, and it
  passes the full creation gate. Rarer, and should usually be corroborated by candidate
  pressure or a themed rejection log.

Two non-reasons to create:

- **Dual membership is fine.** A zettel appearing in two structure notes is normal; never
  create a third note just to give it a single home.
- **A loose fit is not a mandate.** If a zettel fits nowhere, it stays unmapped. That is the
  lazy principle working correctly.

## Lifecycle: split, merge, retire, drift

Gardening periodically reviews existing structure notes, not just incoming candidates:

- **Split** when a note exceeds ~20–25 members or when a subsection develops its own gravity
  (see create-by-split). Oversized hubs stop being maps and start being lists.
- **Merge** when two notes' member sets converge substantially, or their intro paragraphs have
  drifted into describing the same thing. Merge into one, or subordinate one as a member of the
  other — whichever preserves the better traversal.
- **Retire** a note that never grew past its founding members and no longer passes the opening
  test. Fold any still-valuable members into other notes, then delete it. Deleting a structure
  note destroys no knowledge — zettels are untouched; navigation is disposable, content is not.
- **Intro drift.** On each pass, re-read the paragraph against current membership. If the
  cluster's center of gravity moved, rewrite the paragraph (and possibly retitle). Update
  `reviewed` whenever the note is checked, even if unchanged.

## Per-run gardening checklist

For each structure note touched or stale (`reviewed` older than N runs):

1. Resolve every line in `## Candidates (unreviewed)` — promote with role line and placement,
   or remove (logging rejections with reasons).
2. Check size and subsection gravity → split if warranted.
3. Re-read intro paragraph against membership → rewrite on drift.
4. Update `reviewed`.

Globally, once per run:

5. Scan discovery signals (tag co-occurrence, link density, candidate pressure, rejection
   themes) → nominate topics → apply the creation gate.
6. Scan for merge and retire conditions across all structure notes.

## Anti-patterns

- **The dumping ground.** A title so broad ("AI", "misc insights") that everything fits and the
  note navigates nothing.
- **The document mirror.** One structure note per ingested source. That is an outline of a
  document, not a map of the kasten; the cross-source gate exists to block this.
- **The premature hub.** Created at 2–3 members "because it will grow". Lazy means lazy.
- **Content creep.** Multi-paragraph synthesis living in the structure note. Extract it into a
  zettel and link it.
- **Completionism.** Sweeping orphan zettels into hubs so nothing is unmapped. Unmapped is a
  valid state.
- **Title-restating role lines.** A role line that paraphrases the zettel title adds nothing;
  it must say what the zettel *does for this cluster*.

## Defaults and decisions

- **Zettels do not link back to structure notes.** Navigation is one-directional
  (structure → zettel); reverse lookup is a backlinks query, not a stored edge. This keeps
  zettels pure content and keeps gardening the sole writer of the map.
- **Rejection log.** Gardening keeps a lightweight record of rejected candidates (slug, target
  note, reason). Its purpose is the candidate-pressure signal, not accountability. Like the
  garden log itself ([versioning.md](versioning.md)), this lives in the garden commit message —
  no separate log file — so a future garden can grep prior commit messages for a theme.
- **Hierarchy is lazy too.** A top-level index of structure notes is itself a structure note,
  created only when the count of hubs (~10+) makes it earn the opening test.