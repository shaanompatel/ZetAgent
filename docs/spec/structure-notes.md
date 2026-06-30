# Spec — Structure notes (MOCs)

Structure notes are the navigation layer (Maps of Content). They are **lazy**: created only
after a cluster has demonstrably formed in the kasten, never preemptively. Preemptive hubs are
the road back to wiki-land (design doc §5.3).

They are also where **topical co-membership lives** — the relationship the link vocabulary
deliberately omits (no "related"/"see-also" relation, [links.md](links.md) §1). Claims that
belong together but have no honest typed link between them are gathered here, not wired
pairwise.

## Ownership: structure notes are a gardening artifact (not brain-, not ingestion-driven)

Creation and curation of structure notes belong to **[gardening](gardening.md)**, the one
sanctioned editor of the curated map. This is a deliberate decoupling:

- **Not the brain.** An earlier draft triggered MOCs off "the primary brain has observed a
  cluster." The brain is agent-centric meta-knowledge (design doc §4.2); a structure note is a
  map over the *kasten's own* link/concept topology — the cluster signal lives entirely in the
  kasten graph and is computable without the brain. The brain was only ever a vehicle for the
  *laziness* property ("observed across more than one ingestion"), and gardening supplies that
  property natively: it runs periodically, by definition after many ingestions, with no
  in-the-moment ingestion pressure. So structure notes do **not** depend on the brain and survive
  the brain never being built.
- **Not an ingesting agent's in-the-moment judgment.** A single ingest seeing its own document
  is exactly the preemptive-hub and hub-dilution risk (the run's `latentmoe`/`mtp`
  over-attraction). Ingestion may *propose* (see below); it may not author or curate.

## When gardening creates one

When the kasten graph shows a **coherent hub topic worth navigating** — a body of claims
(roughly **~5+**, enough that a navigation note earns its place) that share concept tags and/or sit
in the neighborhood of a high-degree hub zettel. **Link density is corroborating evidence, not a
requirement** — a structure note is precisely where co-membership *without* pairwise links is
gathered, so a genuine topical grouping qualifies even when its members are sparsely linked. See
[gardening.md](gardening.md) §5 for how candidates are surfaced (by the validity/health script) and
judged (by gardening) — not asserted from an agent's recollection.

**A single rich document may warrant a hub on its own** — what is barred is an *ingesting* agent
minting one in the moment, not single-document origin. A structure note that cannot cite the
**recomputable graph signal** that justified it should not exist.

## Ingestion's only role: append-only candidate proposals (not links)

An ingesting agent that produces a zettel which plausibly extends an **existing** structure note's
cluster may **append a candidate line under that note's `## Candidates (unreviewed)` section** —
and nothing else. It must not touch the curated member list, the prose, the ordering, or
`prompted-by:`; it must not create a new structure note. This is the `brain/inbox.md` pattern
applied to MOCs: cheap capture under ingestion pressure, disciplined promotion in gardening.
(Even with no candidate flagged, a genuinely-belonging zettel will share the cluster's
links/concepts and be caught by the graph signal at the next garden — the candidates section is a
convenience, not the load-bearing path.)

**Candidates are deliberately *not* `[[wikilinks]]`.** A proposal is not a curated edge: it must
not render as a graph link in Obsidian, must not be counted as a link by the validator, and must
be unmistakably distinct from a vetted member so an unreviewed guess never masquerades as one. So
the whole `## Candidates` section carries **no `[[ ]]`**; a candidate is a plain bullet whose first
token is the proposed zettel's slug:

```
- candidate: <zettel-slug> — <proposing-doc> ingest: <one line on why it may belong>
```

Only gardening, on promotion, converts a candidate into a real `- [[member]] — <role>` member
(or removes it). The validator enforces the no-wikilink rule on this section (see
[validity-script.md](validity-script.md)).

## Format

```markdown
---
type: structure
prompted-by: "gardening 2026-06-20: hub topic — 6 zettels sharing {recurrence, attention}, several interlinking around a high-degree hub zettel"
created: 2026-06-20
---

# Recurrence vs. attention tradeoffs

One paragraph: what this cluster is and why it coheres.

- [[attention-removes-the-sequential-bottleneck-of-recurrence]] — the parallelism axis: entry point.
- [[self-attention-connects-all-positions-in-constant-hops]] — the path-length axis.
- [[attention-cost-scales-quadratically-with-sequence-length]] — the cost the trade pays.

## Candidates (unreviewed)
- candidate: some-new-zettel-an-ingest-thinks-belongs — mamba-study ingest: shares {recurrence, selectivity} with this cluster and links to two members
```

- Each **curated** link carries a one-line **role description** — what part of the cluster this
  zettel plays — not a typed relation. Structure notes are navigation, not claims, so the
  typed-link vocabulary does not apply to them.
- `prompted-by:` cites the **recomputable graph signal** (counts, density, shared concepts,
  persistence), not a brain log — so it is auditable and the validator can flag a note whose
  cluster no longer holds.
- The `## Candidates (unreviewed)` section is append-only by ingestion, **carries no `[[ ]]`**
  (validator-enforced), and is **emptied by gardening** (each candidate promoted to a curated
  member with a role line, or removed).

## Dilution guard (gardening)

A curated member must be a **true member of the cluster's theme**, not a metaphorical or
thematic resemblance to it. A loose analogy dressed as membership is the hub-junk-drawer failure
mode (the run's `latentmoe`/`mtp` pulled into a *context*-compression cluster by a metaphorical
sense of "compression"). When promoting a candidate, gardening applies the same precision bar the
hierarchical link axis uses ([links.md](links.md)): genuine instance-of, not "shares a theme."
Theme-kinship that is real but loose belongs in the prose, or as a separate cluster, not as a
curated member.
