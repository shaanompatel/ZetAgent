---
type: zettel
concepts: [attention]
created: 2026-06-18
kind: inference
---

# Dot-product similarity is a fragile compatibility primitive for attention

Scaled dot-product attention divides query-key products by √d_k (the square root of the key dimension) to counteract softmax saturation: when d_k is large, dot products grow in magnitude, pushing the softmax into regions where gradients are vanishingly small. The √d_k factor is derived from a variance argument — if queries and keys have unit-variance components, the dot product has variance d_k, so dividing by √d_k restores unit variance. But this fix addresses only the scale problem, not the question of whether dot-product is the right similarity measure. The ablation in this paper (Table 3, row B) shows that reducing d_k — which limits how large dot products can grow — hurts model quality, and the authors explicitly note this "suggests that determining compatibility is not easy and that a more sophisticated compatibility function than dot product may be beneficial." This means the paper introduces scaled dot-product attention as a practical choice while simultaneously reporting evidence that dot-product is a limited primitive. The fragility is inherent: dot-product similarity is a linear projection of two vectors, sensitive to magnitude and insensitive to the geometry of the compatibility task.

> agent inference: This suggests that scaled dot-product attention is best understood as a computationally convenient approximation to an ideal compatibility function, not as a theoretically motivated choice. The scaling is a patch, and the ablation hints that the underlying primitive may need replacement in architectures with small d_k or specialized compatibility requirements.

## Links

- qualifies [[self-attention-connects-all-positions-in-constant-hops]] — the fragility of the dot-product primitive is a limit on *how well* the O(1) connectivity actually works; the connections exist but their quality depends on a fragile similarity measure.
- supports [[attention-is-soft-content-addressable-memory]] — content-addressable memory requires a probe that reliably retrieves relevant entries; if the similarity function (dot-product) is fragile, the quality of retrieval is compromised.

## Sources

- [[attention-is-all-you-need#^aiayn-26]]
- [[attention-is-all-you-need#^aiayn-27]]
- [[attention-is-all-you-need#^aiayn-28]]
- [[attention-is-all-you-need#^aiayn-29]]
- [[attention-is-all-you-need#^aiayn-67]]
- [[attention-is-all-you-need#^aiayn-70]]
