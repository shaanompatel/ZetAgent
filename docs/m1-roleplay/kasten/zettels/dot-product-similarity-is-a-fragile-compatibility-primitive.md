---
type: zettel
concepts: [attention, training-stability]
created: 2026-06-12
kind: inference
---

# Dot-product similarity is a fragile compatibility primitive

The function that decides how strongly a query matches a key — a raw dot product — appears to be
the weakest part of the attention mechanism, on three converging pieces of evidence. It is
numerically fragile: dot-product magnitudes grow with key dimension and must be rescaled by √d_k
to keep the softmax out of its flat, no-gradient regime. It is capacity-limited: shrinking the
key dimension measurably degrades quality, implying the comparison needs room to encode
distinctions that a low-dimensional dot product cannot. And its own designers hedge that "a more
sophisticated compatibility function" might do better. Taken together these suggest the choice of
dot-product similarity is a convenient, fast default rather than a principled one — a standing
invitation for learned or higher-capacity similarity functions to replace it.

> agent inference: the paper documents the √d_k fix and the d_k ablation and offers the hedge,
> but does not itself conclude the primitive is fragile; that synthesis is the agent's.

## Links

- extends [[scaling-dot-products-prevents-softmax-gradient-collapse]] — generalizes that one numerical fix into the broader claim that the underlying similarity primitive is fragile, drawing additionally on the key-dimension ablation.

## Sources

- [[attention-is-all-you-need#^aiayn-11]]
- [[attention-is-all-you-need#^aiayn-12]]
- [[attention-is-all-you-need#^aiayn-27]]
