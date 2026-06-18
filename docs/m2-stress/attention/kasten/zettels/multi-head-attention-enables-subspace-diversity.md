---
type: zettel
concepts: [multi-head-attention, attention]
created: 2026-06-16
kind: synthesis
---

# Multi-head attention enables subspace diversity

A single attention head with full-dimensionality queries, keys, and values computes one weighted average over all positions. Averaging collapses the multiple distinct types of relationships any position may simultaneously hold with others — syntactic, semantic, positional — into a single distribution. Multi-head attention addresses this by projecting queries, keys, and values into h different lower-dimensional subspaces, computing attention independently in each, then concatenating and projecting the results.

The mechanism's value is specifically as a diversity mechanism: each head is free to learn a distinct compatibility criterion over the same inputs, capturing a different relational aspect. Ablation confirms both ends of this: too few heads (h=1) loses 0.9 BLEU because diversity collapses; too many heads also hurts quality because each head's d_k shrinks, making dot-product compatibility less reliable. The sweet spot at h=8 with d_k=64 balances diversity against per-head quality.

The synthesis: multi-head attention is not simply multiple attention computations in parallel — its value is that it makes the compatibility criterion itself a learnable mixture over subspaces rather than a single fixed-dimensional dot product.

## Links

- extends [[attention-is-content-addressing]] — multi-head attention is an extension of content-addressing that allows the compatibility function to be computed in parallel across multiple learned subspaces rather than a single global one.
- supported-by [[dot-product-similarity-is-a-fragile-compatibility-primitive]] — the per-head dimensionality reduction (d_k = d_model/h) partially mitigates the dot-product fragility, providing a mechanism-level reason for why multiple heads are beneficial beyond just diversity.

- supported-by [[attention-heads-specialize-on-distinct-linguistic-tasks]] — the empirical observation that heads learn distinct behaviors provides direct evidence for the diversity mechanism this zettel predicts.
- extended-by [[scaled-dot-product-attention-divides-by-sqrt-dk]] — the scaled dot-product operation is the mechanism applied inside each head; multi-head attention builds on it by running it in parallel subspaces.

## Sources

- [[attention-is-all-you-need#^aiayn-19]]
- [[attention-is-all-you-need#^aiayn-20]]
- [[attention-is-all-you-need#^aiayn-21]]
- [[attention-is-all-you-need#^aiayn-44]]
