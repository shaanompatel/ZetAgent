---
type: zettel
concepts: [attention]
created: 2026-06-30
kind: distilled
---

# An attention output is a weighted sum of values, weighted by query-key compatibility

An attention function maps a query and a set of key-value pairs to an output. The output is
computed as a weighted sum of the values, where the weight assigned to each value comes from a
compatibility function between the query and that value's corresponding key. In scaled
dot-product attention specifically, compatibility is computed as the dot product of the query and
key vectors, divided by the square root of the key dimension, then passed through a softmax to
produce the weights used in the sum.

## Links

- generalizes [[dot-product-similarity-is-a-fragile-compatibility-primitive]] — the general query-key-value weighting scheme is the structure that the specific dot-product compatibility choice (and its fragility) sits inside.

## Sources

- [[attention-is-all-you-need#^aiayn-17]]
- [[attention-is-all-you-need#^aiayn-18]]
