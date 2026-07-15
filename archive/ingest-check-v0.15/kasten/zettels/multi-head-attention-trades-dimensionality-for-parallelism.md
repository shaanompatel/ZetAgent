---
type: zettel
concepts: [multi-head-attention, attention, parallelism]
created: 2026-07-08
kind: reframing
---

# Multi-head attention trades reduced per-head dimensionality for parallel representation learning

Instead of computing attention once with full d_model-dimensional queries, keys, and values, multi-head attention splits into h parallel attention heads. Each head operates on lower-dimensional projections (d_k = d_model/h), then results are concatenated. This design allows the model to jointly attend to information from different representation subspaces at different positions. The total computational cost remains similar to single-head attention because each head's reduced dimensionality offsets the parallelism cost.

## Links

- extends [[self-attention-removes-sequential-bottleneck]] — multi-head attention enables the model to better exploit the constant path length of pure attention.
- supports [[single-attention-head-degrades-performance-while-too-many-heads-also-hurts]] — the 8-head design is optimal precisely because it balances dimensionality reduction against representational capacity.
- supported-by [[scaled-dot-product-attention-divides-by-sqrt-dk]] — the √d_k scaling is necessary precisely because multi-head divides into smaller d_k per head.
- contextualized-by [[transformer-uses-stacked-identical-layers-with-residuals-and-normalization]] — multi-head attention is a core component of each transformer layer.

## Sources

- [[attention-is-all-you-need#^aiayn-31]]
- [[attention-is-all-you-need#^aiayn-32]]
- [[attention-is-all-you-need#^aiayn-33]]
