---
type: zettel
concepts: [attention, dot-product, scaling]
created: 2026-07-08
kind: distilled
---

# Scaled dot-product attention divides by √d_k to counteract softmax saturation

In scaled dot-product attention, query-key dot products are divided by the square root of the key dimension (√d_k) before applying softmax. This scaling is necessary because at large d_k values, dot products grow large in magnitude, pushing the softmax function into regions where gradients are extremely small, degrading training stability. For small d_k, additive attention and unscaled dot-product attention perform similarly, but unscaled dot-product fails at scale without the √d_k correction.

## Links

- exemplifies [[dot-product-similarity-is-fragile-without-scaling]] — the √d_k scaling is concrete evidence of the structural fragility of dot-product as a compatibility function.
- supports [[attention-key-dimension-dk-strongly-affects-translation-quality]] — scaling by √d_k is necessary precisely because d_k affects gradient flow and model quality.
- supports [[multi-head-attention-trades-dimensionality-for-parallelism]] — multi-head attention reduces per-head dimension to 64, necessitating the √d_k scaling to avoid softmax saturation.

## Sources

- [[attention-is-all-you-need#^aiayn-24]]
- [[attention-is-all-you-need#^aiayn-28]]
