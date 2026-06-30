---
type: zettel
concepts: [attention]
created: 2026-06-30
kind: open-question
---

# Whether dot-product is the right compatibility function for attention, versus a learned or otherwise more sophisticated alternative, is left unresolved

Scaled dot-product attention uses a fixed, hand-designed similarity function (a dot product, with
an analytically-derived 1/√d_k rescaling) to score query-key compatibility. An ablation on
attention key size shows quality degrading as the key dimension shrinks, and the paper's authors
themselves read this as suggesting a more sophisticated compatibility function than dot product
could help. Yet no such alternative is tried or specified, and the rescaling itself is an
analytical fix (derived from a variance argument under an independence assumption) rather than a
learned correction the model discovers on its own — leaving open whether a learned temperature, a
learned similarity function, or some other compatibility measure would outperform the fixed
dot-product-plus-scaling choice used throughout the paper.

## Links

- supported-by [[dot-product-similarity-is-a-fragile-compatibility-primitive]] — that note draws out the specific evidence (the scaling fix, the d_k ablation) that motivates leaving this question open rather than treating dot product as settled.

## Sources

- [[attention-is-all-you-need#^aiayn-21]]
- [[attention-is-all-you-need#^aiayn-49]]
