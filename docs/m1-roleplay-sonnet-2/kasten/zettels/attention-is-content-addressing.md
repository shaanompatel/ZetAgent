---
type: zettel
concepts: [attention, content-addressing]
created: 2026-06-15
kind: reframing
---

# Attention is content-addressing

Attention operates by producing a set of queries, comparing each query against a set of keys by a compatibility function, and returning a weighted sum of values — exactly the pattern of a content-addressable memory: what you retrieve is determined by what you ask, not by where it sits. The mechanism is "soft" in that it distributes weight across all keys rather than selecting one sharply, but the retrieval logic is content-based throughout. This reframing matters because it separates what attention does (content-lookup) from how it is implemented (dot-product scaled by 1/sqrt(d_k) followed by softmax), making it easier to see what could be replaced: the dot-product compatibility function is one choice, not an essential feature of content-addressing. In the Transformer, this content-addressable lookup operates over all positions of the input sequence simultaneously, replacing the position-indexed sequential lookup that recurrent hidden states perform.

## Links

- exemplifies [[content-addressing-trades-locality-for-distance-invariance]] — attention is the primary running instance of content-addressing in sequence models; it instantiates the trade of positional locality for query-driven access.
- prerequisite [[dot-product-compatibility-is-fragile-at-large-dimension]] — understanding why 1/sqrt(d_k) scaling is needed requires first grasping that dot-product is the specific compatibility function chosen here and that its magnitude grows with dimension.
- extended-by [[multi-head-attention-recovers-subspace-diversity-lost-by-single-head-averaging]] — multi-head attention runs several content-addressable lookups in parallel to recover diversity that a single soft average loses.
- qualified-by [[dot-product-compatibility-is-fragile-at-large-dimension]] — the dot-product compatibility primitive used in attention is fragile at large d_k, which qualifies how cleanly the content-addressing framing holds in practice.

## Sources

- [[attention-is-all-you-need#^aiayn-18]]
- [[attention-is-all-you-need#^aiayn-19]]
