---
type: zettel
concepts: [attention, ablation, dimensionality]
created: 2026-07-08
kind: distilled
---

# Reducing attention key dimension d_k substantially hurts model translation quality

Ablation experiments show that smaller key/query dimensions d_k produce worse model performance on English-German translation. This finding suggests that the dimensionality of the query-key compatibility space is a critical bottleneck for attention's expressiveness. Combined with the √d_k scaling requirement (which prevents the same softmax-saturation problem from worsening at scale), this evidence points to d_k as a fundamental architectural hyperparameter that cannot be freely reduced without performance loss.

## Links

- supported-by [[scaled-dot-product-attention-divides-by-sqrt-dk]] — the d_k sensitivity likely manifests precisely because of the √d_k scaling requirement.
- supports [[transformer-achieves-state-of-art-translation-with-lower-training-cost]] — d_k=64 in the 8-head design is part of the optimal architecture for translation.

## Sources

- [[attention-is-all-you-need#^aiayn-64]]
- [[attention-is-all-you-need#^aiayn-65]]
- [[attention-is-all-you-need#^aiayn-66]]
