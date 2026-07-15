---
type: zettel
concepts: [attention, dot-product]
created: 2026-07-08
kind: inference
---

# Dot-product similarity is a fragile compatibility primitive that requires scale correction

The repeated need to scale dot-product attention by √d_k (and the finding that unscaled dot-product fails catastrophically at large d_k while additive attention does not) suggests that dot-product similarity is fundamentally limited as a query-key compatibility function. The variance problem that manifests as gradient death in the softmax is not incidental — it reflects a structural fragility in using dot products for attention. This is evidence that better compatibility functions may help, as the paper's authors themselves note.

## Links

- generalizes [[scaled-dot-product-attention-divides-by-sqrt-dk]] — the √d_k scaling fix is a concrete instance of the broader fragility of dot-product similarity.

## Sources

- [[attention-is-all-you-need#^aiayn-26]]
- [[attention-is-all-you-need#^aiayn-28]]
- [[attention-is-all-you-need#^aiayn-29]]
