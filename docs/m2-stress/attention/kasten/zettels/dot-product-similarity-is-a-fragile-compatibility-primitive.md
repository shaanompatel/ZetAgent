---
type: zettel
concepts: [attention, content-addressing]
created: 2026-06-16
kind: inference
---

# Dot-product similarity is a fragile compatibility primitive

The Transformer's attention uses dot-product similarity to measure query-key compatibility, but this primitive has a structural fragility: when query and key vectors have independent components with mean 0 and variance 1, the dot product has variance equal to d_k (the key dimension). As d_k grows, raw dot products grow in magnitude, pushing the softmax into regions of near-zero gradient and degrading learning. The √d_k scaling factor is a direct patch on this flaw.

Ablation evidence goes further: even with scaling, reducing d_k hurts model quality — a result interpreted as evidence that determining compatibility is not easy and that a more sophisticated compatibility function than dot product may be beneficial. By extension — this is agent inference — the scaling fix addresses the saturation symptom but does not resolve the underlying question of whether dot-product similarity is the right geometric measure for query-key compatibility in attention.

This fragility is non-obvious because dot-product attention is praised for its speed and practicality, and the scaling fix seems to resolve the problem. The ablation reveals that the fix is incomplete: the model is still sensitive to d_k, suggesting the similarity function itself is a bottleneck.

## Links

- qualifies [[attention-is-content-addressing]] — the content-addressing abstraction is sound, but the specific compatibility function (dot product) used in practice is fragile and may not be the best realization of it.
- supports [[multi-head-attention-enables-subspace-diversity]] — one motivation for multiple heads at reduced d_k is that each head operates in a smaller space where dot-product compatibility may be more reliable.
- generalizes [[scaled-dot-product-attention-divides-by-sqrt-dk]] — the fragility claim organizes the specific scaling fix under a higher-level principle: the fix is a patch on a structural limitation of dot-product similarity, not a full solution.

- extended-by [[multi-head-attention-enables-subspace-diversity]] — multi-head attention's per-head dimensionality reduction partially mitigates the fragility this zettel identifies, making the fragility a supporting motivation for the multi-head design.

## Sources

- [[attention-is-all-you-need#^aiayn-17]]
- [[attention-is-all-you-need#^aiayn-18]]
- [[attention-is-all-you-need#^aiayn-45]]
