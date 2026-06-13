# Spec — Structure notes (MOCs)

Structure notes are the navigation layer (Maps of Content). They are **lazy**: created only
when the primary brain has observed a cluster forming, never preemptively. Preemptive hubs are
the road back to wiki-land (design doc §5.3).

They are also where **topical co-membership lives** — the relationship the link vocabulary
deliberately omits (no "related"/"see-also" relation, [links.md](links.md) §1). Claims that
belong together but have no honest typed link between them are gathered here, not wired
pairwise.

## When to create one

Only when the brain's observations record a cluster: e.g. ≥5 zettels repeatedly co-traversed,
or sharing dense links / concept tags, noticed over more than the single ingestion that created
them. A structure note that cannot cite the observation that prompted it should not exist.

## Format

```markdown
---
type: structure
prompted-by: "brain/log/2026-06-20-1.md — cluster observation: recurrence-vs-attention tradeoffs"
created: 2026-06-20
---

# Recurrence vs. attention tradeoffs

One paragraph: what this cluster is and why it coheres.

- [[attention-removes-the-sequential-bottleneck-of-recurrence]] — the parallelism axis: entry point.
- [[self-attention-connects-all-positions-in-constant-hops]] — the path-length axis.
- [[attention-cost-scales-quadratically-with-sequence-length]] — the cost the trade pays.
```

- Each listed link carries a one-line **role description** — what part of the cluster this
  zettel plays — not a typed relation. Structure notes are navigation, not claims, so the
  typed-link vocabulary does not apply to them.
- `prompted-by:` must cite the brain observation that justified creation.
