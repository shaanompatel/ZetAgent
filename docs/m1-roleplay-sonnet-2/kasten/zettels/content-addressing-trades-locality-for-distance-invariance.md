---
type: zettel
concepts: [content-addressing, attention, path-length]
created: 2026-06-15
kind: reframing
---

# Content-addressing trades locality for distance-invariance

A retrieval mechanism can be keyed on position (fetch item at index i) or on content (fetch item most compatible with query q). Position-based access is local by design: nearness in the index implies something about the relationship. Content-based access discards the index entirely, treating all items as equally accessible candidates regardless of where they sit. The Transformer's attention mechanism embodies this trade: by computing compatibility between a query and every key simultaneously, every output position can draw from every input position at equal cost, independent of distance. The gain is distance-invariance — no position is structurally harder to reach than another. The cost is that sequence order, which position-keyed access encoded for free, must now be supplied externally. In the Transformer this cost is paid by adding positional encodings to the input embeddings before the first attention layer.

## Links

- generalizes [[attention-is-content-addressing]] — attention in the Transformer is the specific instance; this claim names the general mechanism and its trade-off, applicable to any content-addressable memory system.
- contextualized-by [[removing-recurrence-makes-sequence-order-a-learned-representation-choice]] — this trade is what makes order-as-choice possible: once positions are equally accessible, the architecture has no built-in order preference, so order must be explicitly injected and learned.
- qualified-by [[self-attention-quadratic-cost-is-the-price-of-distance-invariance]] — distance-invariance is not free; achieving it by attending over all pairs costs O(n^2) per layer, so the trade has a computational price as well as the representational one.
- qualified-by [[distance-invariance-vs-locality-as-default-for-sequence-modeling-is-unresolved]] — whether abandoning locality in favor of full distance-invariance is always the right trade is unresolved; the tension note complicates this note's framing.

## Sources

- [[attention-is-all-you-need#^aiayn-11]]
- [[attention-is-all-you-need#^aiayn-18]]
- [[attention-is-all-you-need#^aiayn-28]]
