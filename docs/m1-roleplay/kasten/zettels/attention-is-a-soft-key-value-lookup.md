---
type: zettel
concepts: [attention, content-addressing]
created: 2026-06-12
kind: distilled
---

# Attention is a soft key-value lookup

An attention function takes a query and a set of key–value pairs and returns a
weighted sum of the values, where each weight is the compatibility of the query
with that value's key. It is a differentiable associative lookup: instead of
selecting one entry, every value contributes in proportion to how well its key
matches the query. This framing explains attention's indifference to distance —
retrieval is keyed on content match, not on position — and makes the rest of the
machinery (scaling, multiple heads, masking) legible as engineering around a
lookup primitive.

## Links

- extended-by [[multi-head-attention-restores-resolution-lost-to-averaging]] — that note refines the single lookup into several parallel lookups across different subspaces.
- extended-by [[attention-needs-injected-position-information]] — that note derives permutation-invariance from content-keyed retrieval and the position-injection it forces.
- extended-by [[scaling-dot-products-prevents-softmax-gradient-collapse]] — that note adds the numerical conditioning this lookup requires once key dimension grows.
- extended-by [[content-addressing-trades-locality-for-distance-invariance]] — that note reframes the lookup as a tradeoff: distance-invariance bought by discarding locality.

## Sources

- [[attention-is-all-you-need#^aiayn-10]]
- [[attention-is-all-you-need#^aiayn-11]]
