---
type: zettel
concepts: [attention, content-addressing]
created: 2026-06-22
kind: inference
---

# Dot-product similarity is a fragile compatibility function for attention

The Transformer's attention uses dot-product between query and key vectors as the compatibility function — the measure that determines how strongly a query attends to each key. This choice is pragmatic rather than principled: it is fast, differentiable, and amenable to matrix-multiplication acceleration. But it carries a structural fragility: at large key/query dimension d_k, dot products grow large in magnitude and push softmax into near-zero-gradient regions, requiring a corrective √d_k scaling factor. More tellingly, the ablation study in the Transformer paper shows that reducing d_k (row B of the ablation table) hurts translation quality, and the authors explicitly suggest this signals that a "more sophisticated compatibility function" may be beneficial. This is the evidence base for the inference; the paper does not itself call dot-product fragile. The fragility is inferential: a mechanism that requires an ad hoc scaling fix and produces worse results when its dimensionality is reduced is showing the seams of a convenience choice, not a principled design. Whether a better compatibility function (additive, kernel-based, or learned) would outperform at scale remains an open question.

> agent inference: The claim that dot-product is a fragile choice is drawn from two pieces of evidence together — the variance argument motivating √d_k and the d_k ablation — neither of which the authors frame this way explicitly. This is my interpretation of what the evidence implies.

## Links

- qualifies [[attention-is-content-addressing-over-key-value-memory]] — the fragility of the dot-product similarity function complicates the clean content-addressing picture without overturning the general mechanism.
- supports [[open-question-what-is-the-right-compatibility-function-for-attention]] — the evidence for fragility (√d_k fix, d_k ablation) is the basis for the open question being genuinely unresolved.
- supported-by [[scaled-dot-product-attention-scales-by-sqrt-dk-to-prevent-saturation]] — the √d_k scaling fix and the variance argument underlying it are primary evidence for this fragility claim.

## Sources

- [[attention-is-all-you-need#^aiayn-19]]
- [[attention-is-all-you-need#^aiayn-20]]
- [[attention-is-all-you-need#^aiayn-21]]
- [[attention-is-all-you-need#^aiayn-52]]
- [[attention-is-all-you-need#^aiayn-53]]
