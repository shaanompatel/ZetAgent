---
type: zettel
concepts: [multi-head-attention, attention]
created: 2026-06-30
kind: synthesis
---

# Multi-head attention recovers representation diversity that a single attention head's averaging suppresses

A single attention head computes one weighted average of values per query, which forces all of the
information that head extracts through one compatibility judgment and one resulting blend — useful
relationships that would call for attending differently to different representation subspaces get
averaged together and inhibited. Multi-head attention addresses this by linearly projecting
queries, keys, and values into several lower-dimensional subspaces, running attention independently
in each, and concatenating the results before a final projection: each head can specialize in a
different kind of relationship (and, per the visualized examples, heads do end up capturing
distinct phenomena such as long-distance syntactic dependencies and anaphora resolution) rather
than all of them being collapsed into a single averaged view. Because each head operates at reduced
dimensionality (d_k = d_v = d_model / h), the total computation is held roughly constant relative
to one full-dimensional head — the diversity gain does not come from simply adding more compute.

## Links

- supports [[attention-heads-specialize-without-explicit-supervision]] — the architectural reason multiple heads have room to specialize at all is exactly this averaging-recovery property.

## Sources

- [[attention-is-all-you-need#^aiayn-09]]
- [[attention-is-all-you-need#^aiayn-22]]
- [[attention-is-all-you-need#^aiayn-23]]
- [[attention-is-all-you-need#^aiayn-24]]
