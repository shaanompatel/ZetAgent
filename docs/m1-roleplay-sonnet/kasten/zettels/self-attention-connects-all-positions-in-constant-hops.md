---
type: zettel
concepts: [attention, path-length, parallelism, recurrence]
created: 2026-06-12
kind: distilled
---

# Self-attention connects all positions in constant hops

In a self-attention layer, every position can directly attend to every other position in a single operation — the path length between any two positions is O(1), regardless of sequence length. A recurrent layer requires O(n) sequential operations to propagate information from position 1 to position n, because information must pass through every intermediate state. A convolutional layer with kernel width k requires O(n/k) layers stacked before all positions can interact (contiguous kernels) or O(log_k(n)) layers (dilated). The O(1) path length of self-attention is the structural reason long-range dependencies are easier to learn: gradient signals from distant positions do not have to traverse a long chain of nonlinear transformations to connect. The tradeoff is that self-attention's per-layer complexity is O(n^2 * d) — the quadratic cost of computing all pairwise interactions — as opposed to O(n * d^2) for recurrence.

## Links

- extends [[attention-is-content-addressing]] — the O(1) path length is a direct consequence of content-based retrieval: any position can be directly addressed by content rather than reached by traversal.
- extends [[recurrence-forces-sequential-computation]] — this note makes the path-length comparison precise: O(1) vs. O(n) sequential operations.
- extended-by [[attention-path-length-advantage-costs-quadratic-sequence-complexity]] — the O(n^2) per-layer cost is the structural price of the O(1) path length.
- extended-by [[self-attention-is-faster-than-recurrence-when-n-less-than-d]] — the parallelism advantage (O(1) sequential ops) combines with per-layer efficiency when n < d to make self-attention dominant in the typical NLP regime.
- extended-by [[transformer-achieves-sota-at-fraction-of-prior-training-cost]] — the O(1) sequential operations is the mechanistic source of the training efficiency gain reported empirically.
- extended-by [[dot-product-compatibility-is-a-fragile-primitive]] — the path-length advantage assumes attention weights are meaningful; a poorly calibrated compatibility function undermines the theoretical advantage.

## Sources

- [[attention-is-all-you-need#^aiayn-33]]
- [[attention-is-all-you-need#^aiayn-34]]
- [[attention-is-all-you-need#^aiayn-35]]
