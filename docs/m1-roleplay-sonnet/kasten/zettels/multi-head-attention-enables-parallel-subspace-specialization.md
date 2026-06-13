---
type: zettel
concepts: [multi-head-attention, attention, parallelism]
created: 2026-06-12
kind: synthesis
---

# Multi-head attention enables parallel subspace specialization

A single attention function over d_model-dimensional representations produces one weighted mixture of values — all the information about what to attend to is collapsed into a single set of weights. Multi-head attention instead projects the queries, keys, and values h times into lower-dimensional subspaces (d_k = d_v = d_model / h), runs attention independently in each, then concatenates and re-projects the results. This lets different heads specialize on different aspects of the input simultaneously: one head may track syntactic dependencies, another coreference, another positional proximity. The total computational cost is similar to single-head attention at full dimensionality because the per-head dimension reduction compensates for running h computations. The empirical ablation confirms the gain is real: both single-head attention and 32-head attention are worse than 8-head attention at the same total compute, suggesting the parallelism enables genuine specialization rather than being a free lunch. The attention visualizations (Figures 3–5) show qualitatively different behaviors across heads at the same layer, consistent with this interpretation.

## Links

- extends [[attention-is-content-addressing]] — multi-head attention runs multiple content-addressing lookups simultaneously over learned projections, increasing the number of distinguishable content features retrievable in one step.
- extended-by [[attention-heads-specialize-on-distinct-linguistic-tasks]] — the empirical evidence from attention visualizations supports the specialization interpretation.
- extended-by [[dot-product-compatibility-is-a-fragile-primitive]] — each head's compatibility function is still dot-product; the head-count ablation showing sensitivity to head count is further evidence that the primitive is delicate.

## Sources

- [[attention-is-all-you-need#^aiayn-20]]
- [[attention-is-all-you-need#^aiayn-21]]
- [[attention-is-all-you-need#^aiayn-22]]
- [[attention-is-all-you-need#^aiayn-23]]
- [[attention-is-all-you-need#^aiayn-47]]
