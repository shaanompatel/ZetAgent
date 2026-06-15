---
type: zettel
concepts: [attention, softmax-saturation, content-addressing]
created: 2026-06-15
kind: inference
---

# Dot-product compatibility is fragile at large key dimension

> agent inference: the paper does not state this claim directly but it is the natural abstraction of three converging pieces of evidence.

The dot-product used in scaled dot-product attention becomes unreliable as a compatibility function when the key dimension d_k is large. Mechanically: for independent random vectors with zero mean and unit variance, the dot product has variance d_k, so its magnitude grows as sqrt(d_k); a large-magnitude input to softmax pushes outputs near 0 or 1, producing near-zero gradients (softmax saturation). The fix — dividing by sqrt(d_k) — stabilizes the regime. Further evidence that dot-product is the fragile part, not just an inconvenience: the ablation in which reducing d_k (making dot products smaller at a given architecture scale) hurts model quality, and the paper's explicit caveat that "a more sophisticated compatibility function than dot product may be beneficial." Together these suggest dot-product is a pragmatic choice — fast and parallelizable — but not the best possible compatibility primitive. The fragility is a property of the primitive, not of content-addressing in general.

## Links

- qualifies [[attention-is-content-addressing]] — attention as content-addressing is correct and useful, but dot-product fragility complicates the mechanism without overturning it; a better compatibility primitive could keep the content-addressing logic while fixing the fragility.
- prerequisite-for [[attention-is-content-addressing]] — understanding why 1/sqrt(d_k) scaling is needed requires grasping this fragility first; attention-is-content-addressing takes the scaled dot-product as its working implementation.

## Sources

- [[attention-is-all-you-need#^aiayn-21]]
- [[attention-is-all-you-need#^aiayn-46]]
- [[attention-is-all-you-need#^aiayn-19]]
