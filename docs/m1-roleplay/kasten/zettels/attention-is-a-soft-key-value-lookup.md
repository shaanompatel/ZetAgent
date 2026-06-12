---
type: zettel
concepts: [attention]
created: 2026-06-12
contradicted-by: []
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

## Sources

- [[attention-is-all-you-need#^aiayn-10]]
- [[attention-is-all-you-need#^aiayn-11]]
