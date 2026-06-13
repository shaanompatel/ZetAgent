---
type: zettel
concepts: [attention, softmax-saturation, content-addressing]
created: 2026-06-12
kind: inference
---

# Dot-product compatibility is a fragile primitive

> agent inference: this claim goes beyond what the paper asserts directly; it synthesizes the √d_k fix, the ablation result on d_k reduction, and the authors' own hedge.

The Transformer uses dot-product between query and key vectors as its compatibility function — the mechanism that determines how much each value is attended. This choice has a structural fragility: when key dimensionality d_k is large, dot products between randomly initialized vectors grow large in magnitude (variance scales with d_k), which pushes softmax inputs into saturation regions where gradients become vanishingly small. The fix — dividing by √d_k — is purely corrective engineering, not a principled choice of compatibility function. The ablation (Table 3B) showing that reducing d_k hurts quality even when total compute is held constant is further evidence: dot-product compatibility is sensitive to the key-space geometry in ways the paper does not fully characterize. The authors themselves hedge in the ablation discussion that a more sophisticated compatibility function may be beneficial. By extension, the whole content-addressing mechanism is only as good as the compatibility primitive — and the paper ships with one that requires a patch and that the authors themselves suspect is not optimal.

## Links

- extends [[attention-is-content-addressing]] — dot-product is the specific implementation of the content-matching function; its fragility is a limitation of this particular realization of content-addressing.
- extends [[self-attention-connects-all-positions-in-constant-hops]] — the path-length advantage assumes attention weights are meaningful; if the compatibility function is poorly calibrated, those weights are noise and the advantage evaporates.
- extends [[multi-head-attention-enables-parallel-subspace-specialization]] — each of the h parallel heads uses dot-product compatibility; the head-count sensitivity in the ablation is evidence that the per-head primitive is brittle.

## Sources

- [[attention-is-all-you-need#^aiayn-17]]
- [[attention-is-all-you-need#^aiayn-18]]
- [[attention-is-all-you-need#^aiayn-19]]
- [[attention-is-all-you-need#^aiayn-48]]
- [[attention-is-all-you-need#^aiayn-63]]
