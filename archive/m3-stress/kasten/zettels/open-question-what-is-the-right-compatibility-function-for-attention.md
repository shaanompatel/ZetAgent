---
type: zettel
concepts: [attention, content-addressing]
created: 2026-06-22
kind: open-question
---

# Whether dot-product is the right compatibility function for attention is unresolved

The Transformer uses dot-product similarity between query and key vectors to determine attention weights, scaled by √d_k. The paper's own ablation (varying d_k) shows that reducing this dimension hurts translation quality, and the authors explicitly note this may indicate "a more sophisticated compatibility function" could be beneficial. The alternatives at the time of writing were additive attention (a feed-forward network computes compatibility) — which outperforms unscaled dot-product at large d_k but loses the matrix-multiplication efficiency advantage. The question is whether the dot-product, with its implicit geometric similarity assumption (compatible queries and keys lie in similar directions in embedding space), is the right inductive bias for the attention operation, or whether it is merely the fast and differentiable choice that happened to work well. A better compatibility function would need to improve on quality without sacrificing computational efficiency, and it is not clear what structure such a function should have. This question is left open by the paper and is not resolved by the sinusoidal-vs-learned positional encoding ablation, which addresses a different design choice.

## Links

- supported-by [[dot-product-compatibility-is-a-fragile-design-choice]] — the fragility inference provides the evidence base for this open question; the √d_k fix and d_k ablation are what make the question non-trivial.
- qualifies [[attention-is-content-addressing-over-key-value-memory]] — the open question is a complication within the content-addressing frame: the reframing is valid, but the specific similarity primitive it currently uses may not be optimal.

## Sources

- [[attention-is-all-you-need#^aiayn-20]]
- [[attention-is-all-you-need#^aiayn-21]]
- [[attention-is-all-you-need#^aiayn-52]]
- [[attention-is-all-you-need#^aiayn-53]]
