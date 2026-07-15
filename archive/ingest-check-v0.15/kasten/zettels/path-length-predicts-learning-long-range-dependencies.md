---
type: zettel
concepts: [long-range-dependencies, path-length]
created: 2026-07-08
kind: inference
---

# Path length between distant positions predicts difficulty learning long-range dependencies

In neural networks, the maximum path length between any two input and output positions constrains learning ability. A shorter path length indicates that signals can flow more directly, enabling networks to learn dependencies across large distances more readily. Self-attention achieves O(1) maximum path length between any positions, whereas recurrence requires O(n) and convolution requires O(log(n)) or O(n/k) depending on kernel constraints. This structural property is a reliable proxy for the empirical difficulty of capturing long-range phenomena.

## Links

- exemplifies [[self-attention-removes-sequential-bottleneck]] — the constant path length of self-attention is why it removes the sequential bottleneck.
- supports [[transformer-achieves-state-of-art-translation-with-lower-training-cost]] — better path length directly enables learning long-range dependencies better, contributing to translation quality.

## Sources

- [[attention-is-all-you-need#^aiayn-46]]
- [[attention-is-all-you-need#^aiayn-47]]
- [[attention-is-all-you-need#^aiayn-48]]
- [[attention-is-all-you-need#^aiayn-49]]
