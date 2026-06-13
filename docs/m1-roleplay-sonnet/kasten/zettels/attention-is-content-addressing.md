---
type: zettel
concepts: [attention, content-addressing]
created: 2026-06-12
kind: reframing
---

# Attention is content-addressing

Attention computes its output by matching a query against a set of keys and using the match scores to weight a corresponding set of values. This is precisely content-addressing: retrieval is keyed on what the query is (its content vector), not on where in a sequence something is (its position index). A database lookup by primary key is position-addressing; attention is the soft, differentiable analog of looking up by content. The distinction matters because it means attention is fundamentally distance-invariant — a token at position 1 and a token at position 500 are equally accessible if their key vectors are compatible with the query. Recurrence, by contrast, reaches distant tokens only through a chain of intermediate state updates. Framing attention as content-addressing is not just a metaphor; it is the precise structural reason attention can connect any two positions in a constant number of operations regardless of their separation.

## Links

- extended-by [[self-attention-connects-all-positions-in-constant-hops]] — the O(1) path length is the direct consequence of content-addressing rather than position-indexed retrieval.
- extended-by [[dot-product-compatibility-is-a-fragile-primitive]] — the specific compatibility function (dot-product) used to implement content-addressing has failure modes at large dimensionality.
- extended-by [[multi-head-attention-enables-parallel-subspace-specialization]] — multi-head attention is a way of running multiple content-addressing lookups simultaneously over different learned projections.
- extended-by [[ffn-sublayers-are-position-wise-convolutions]] — the FFN/attention division of labor clarifies that attention handles all content-based cross-position routing while FFN handles local per-position transformation.
- extended-by [[attention-path-length-advantage-costs-quadratic-sequence-complexity]] — the O(n^2) per-layer cost is the structural price of making content-addressing complete (all pairs).

## Sources

- [[attention-is-all-you-need#^aiayn-14]]
- [[attention-is-all-you-need#^aiayn-15]]
