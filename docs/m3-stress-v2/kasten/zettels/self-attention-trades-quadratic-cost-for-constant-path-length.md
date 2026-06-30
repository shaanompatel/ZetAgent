---
type: zettel
concepts: [self-attention, path-length, recurrence]
created: 2026-06-30
kind: tension
---

# Self-attention buys constant path length between any two positions at the price of quadratic per-layer cost in sequence length

Self-attention connects every pair of positions in a sequence with a single computational hop, so
the maximum path length between any two positions is constant (independent of sequence length) —
unlike a recurrent layer, where the path length between distant positions grows linearly with
their separation. This is a genuine structural advantage for learning long-range dependencies,
since shorter paths make it easier for gradients and information to flow between distant
positions. But it is not free: a self-attention layer's per-layer computational cost grows
quadratically with sequence length (because every position attends to every other position),
whereas a recurrent layer's cost grows only linearly. Self-attention is faster than recurrence
per-layer only when the sequence length is smaller than the representation dimension — true for
typical sentence-level machine translation with subword tokenization, but not a universal win;
for sufficiently long sequences the quadratic cost can dominate, which is why restricting
self-attention to a local neighborhood (trading some of the constant-path-length property back for
sub-quadratic cost) is flagged as future work rather than dismissed as unnecessary.

## Links

- extended-by [[restricted-self-attention-trades-path-length-back-for-sub-quadratic-cost]] — that note is the proposed (not evaluated) mitigation for the cost side of this very tradeoff.
- supported-by [[recurrence-makes-sequence-order-an-architectural-given]] — the order-injection framing explains structurally why removing recurrence (and accepting this cost) was attractive.
- supported-by [[transformer-trains-with-far-fewer-flops-than-prior-state-of-the-art]] — the measured training-cost win is independent empirical evidence that the constant-path-length side of this tradeoff pays off in practice for the sequence lengths actually used.
- supported-by [[transformer-block-cost-matches-separable-convolution-with-better-path-length]] — shows the constant-path-length side is not merely "expensive but worth it" but actually matches a reasonable convolutional alternative on cost while beating it on path length.
- parallels [[fixed-size-state-vs-full-context-storage-is-the-attention-recurrence-efficiency-axis]] — that note describes the same quadratic-cost-for-effectiveness tradeoff from a different causal account (uncompressed context storage rather than all-pairs connection), a compatible structural reading of the same fact.

## Sources

- [[attention-is-all-you-need#^aiayn-33]]
- [[attention-is-all-you-need#^aiayn-34]]
- [[attention-is-all-you-need#^aiayn-35]]
- [[attention-is-all-you-need#^aiayn-36]]
- [[attention-is-all-you-need#^aiayn-37]]
