---
type: zettel
concepts: [multi-head-attention, attention]
created: 2026-06-22
kind: synthesis
---

# Multi-head attention enables parallel specialization over representation subspaces

A single attention function over the full d_model-dimensional space averages information across all representational dimensions simultaneously, which prevents any one "view" from specializing. Multi-head attention breaks this by projecting queries, keys, and values into h separate lower-dimensional subspaces (d_k = d_model/h per head), running attention independently in each, then concatenating the outputs and projecting back. This allows each head to learn a different compatibility function over a different slice of the representation space. The Transformer paper reports ablation evidence: single-head attention (h=1) drops 0.9 BLEU over the best multi-head setting, and too many heads (h=32, d_k=16) also degrades quality, suggesting a sweet spot where heads have enough dimensionality to represent distinct patterns without over-fragmenting. Attention visualizations further show that distinct heads develop differentiated behavior — some tracking long-distance syntactic dependencies, others resolving coreference, others attending to local structure. The total computational cost at h=8 heads is comparable to single-head attention at full dimensionality, since d_k per head scales inversely with h.

## Links

- exemplifies [[attention-is-content-addressing-over-key-value-memory]] — multi-head attention is a concrete elaboration of content-addressing, running h parallel lookups over projected subspaces and combining the results.
- extends [[scaled-dot-product-attention-scales-by-sqrt-dk-to-prevent-saturation]] — multi-head attention uses scaled dot-product attention as its building block within each head, adding the parallel-projection layer on top.
- contextualized-by [[transformer-separates-cross-position-communication-from-local-computation]] — multi-head attention is the specific form that cross-position communication takes in the Transformer architecture; the separation of concerns gives it its structural role.

## Sources

- [[attention-is-all-you-need#^aiayn-23]]
- [[attention-is-all-you-need#^aiayn-24]]
- [[attention-is-all-you-need#^aiayn-25]]
- [[attention-is-all-you-need#^aiayn-26]]
- [[attention-is-all-you-need#^aiayn-52]]
- [[attention-is-all-you-need#^aiayn-57]]
