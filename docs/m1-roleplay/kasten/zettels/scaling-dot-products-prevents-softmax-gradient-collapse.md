---
type: zettel
concepts: [attention, training-stability]
created: 2026-06-12
kind: distilled
---

# Scaling dot products prevents softmax gradient collapse

For queries and keys with independent mean-0, variance-1 components, their dot
product has variance d_k, so raw attention scores grow with key dimension. Large
scores push the softmax toward saturation, where gradients become vanishingly
small and the attention weights stop learning. Dividing scores by √d_k
renormalizes their variance to 1, keeping the softmax in its responsive range.
A related ablation hints the primitive is crude: shrinking d_k hurts quality,
suggesting dot-product compatibility itself, even well-conditioned, may be a
bottleneck.

## Links

- extends [[attention-is-a-soft-key-value-lookup]] — a numerical conditioning fix the soft lookup requires once key dimensionality grows.
- extended-by [[dot-product-similarity-is-a-fragile-compatibility-primitive]] — that note generalizes this single conditioning fix into the claim that the dot-product primitive is fundamentally fragile.

## Sources

- [[attention-is-all-you-need#^aiayn-11]]
- [[attention-is-all-you-need#^aiayn-27]]
