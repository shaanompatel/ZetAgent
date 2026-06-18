---
type: zettel
concepts: [attention, content-addressing]
created: 2026-06-16
kind: distilled
---

# Scaled dot-product attention divides scores by √d_k

In the Transformer's attention mechanism, queries Q and keys K have dimension d_k, and values V have dimension d_v. The attention output is computed as: Attention(Q, K, V) = softmax(QK^T / √d_k) V. The division by √d_k is the distinguishing feature: raw dot products between d_k-dimensional vectors have variance d_k (when components are mean-0, variance-1), so at large d_k the softmax input grows large enough to push into near-zero gradient regions. Scaling by 1/√d_k normalizes the variance to 1, stabilizing the softmax.

In practice, queries and keys for a whole batch are packed into matrices Q and K and the entire attention matrix is computed simultaneously, making the operation highly parallelizable using matrix multiplication hardware.

## Links

- exemplifies [[attention-is-content-addressing]] — this is one concrete implementation of content-addressing: dot-product similarity as the compatibility function, softmax normalization, value-weighted sum as the output.
- extended-by [[dot-product-similarity-is-a-fragile-compatibility-primitive]] — the scaling fixes the gradient-saturation symptom but ablation evidence shows the dot-product compatibility function itself remains a limitation.
- extended-by [[multi-head-attention-enables-subspace-diversity]] — multi-head attention applies this operation in parallel subspaces rather than once in full dimensionality.

- exemplifies [[dot-product-similarity-is-a-fragile-compatibility-primitive]] — the √d_k fix is a concrete instance of the fragility that zettel identifies; the variance-growth argument is the proof that the fix addresses a real structural problem.

## Sources

- [[attention-is-all-you-need#^aiayn-15]]
- [[attention-is-all-you-need#^aiayn-17]]
- [[attention-is-all-you-need#^aiayn-18]]
