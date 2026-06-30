---
type: zettel
concepts: [attention]
created: 2026-06-30
kind: inference
---

# Dot-product similarity is a fragile compatibility primitive for attention

Scaled dot-product attention measures query-key compatibility with a raw dot product, then rescales
by 1/√d_k before the softmax to counteract a variance problem: as the key dimension d_k grows, dot
products grow large in magnitude and push the softmax into a saturated regime with extremely small
gradients, so the rescaling is needed just to keep the similarity function usable. Separately, an
ablation that shrinks the attention key size (without the scaling fix) shows model quality degrades
— evidence the authors themselves read as suggesting that determining compatibility well is not
easy and that a more sophisticated compatibility function than a plain dot product might improve
results. Together, a similarity primitive that needs an external scale correction to stay
well-behaved, and that degrades when its working dimensionality shrinks, suggests dot-product
compatibility is a fragile default — workable but patched rather than a settled, robust solution —
not a primitive the architecture's success specifically validates as the right choice.

## Links

- supports [[whether-dot-product-is-the-right-attention-compatibility-function-is-unresolved]] — this fragility argument is the evidence that motivates taking the open question seriously rather than assuming dot product is obviously fine.
- exemplifies [[attention-output-is-a-compatibility-weighted-sum-of-values]] — this fragility claim is a specific finding about the compatibility function used inside that general query-key-value weighting scheme.

## Sources

- [[attention-is-all-you-need#^aiayn-20]]
- [[attention-is-all-you-need#^aiayn-21]]
- [[attention-is-all-you-need#^aiayn-49]]
- [[attention-is-all-you-need#^aiayn-50]]
