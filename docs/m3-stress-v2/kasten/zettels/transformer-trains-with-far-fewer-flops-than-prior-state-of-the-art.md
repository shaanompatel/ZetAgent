---
type: zettel
concepts: [self-attention]
created: 2026-06-30
kind: distilled
---

# The Transformer reaches state-of-the-art translation quality at roughly two orders of magnitude less training compute than competing ensembles

On WMT 2014 English-to-French translation, the Transformer (big) model reached a new
state-of-the-art single-model BLEU score using an estimated 2.3×10^19 floating-point operations of
training compute, compared to roughly 1.2×10^21 FLOPs for the best competing ensemble model
(ConvS2S) — about two orders of magnitude less. The same pattern holds on English-to-German: even
the smaller Transformer base model surpassed all previously published single models and ensembles
while using markedly less estimated training compute than any of them. This training-efficiency
gap is the measured, empirical counterpart to the architecture's theoretical reduction in
sequential operations.

## Links

- supports [[self-attention-trades-quadratic-cost-for-constant-path-length]] — this measured training-cost win is independent empirical evidence that the constant-path-length side of that tradeoff pays off in practice at the sequence lengths actually used.

## Sources

- [[attention-is-all-you-need#^aiayn-46]]
