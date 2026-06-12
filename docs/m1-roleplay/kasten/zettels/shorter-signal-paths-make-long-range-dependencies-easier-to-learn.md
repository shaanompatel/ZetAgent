---
type: zettel
concepts: [path-length, long-range-dependencies]
created: 2026-06-12
contradicted-by: []
---

# Shorter signal paths make long-range dependencies easier to learn

How easily a network learns a dependency between two positions is governed by
the length of the forward and backward signal paths connecting them: the more
steps a gradient must traverse, the harder credit assignment across that span
becomes. This elevates maximum path length to a first-class axis — alongside
per-layer cost and parallelizability — for comparing sequence-layer types, and
it is an architectural claim, not a claim about any one mechanism: any design
that shortens position-to-position paths should help with long-range structure.

## Links

## Sources

- [[attention-is-all-you-need#^aiayn-19]]
