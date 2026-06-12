---
type: zettel
concepts: [attention, recurrence, parallelization]
created: 2026-06-12
contradicted-by: []
---

# Attention removes the sequential bottleneck of recurrence

Recurrent models compute each hidden state from the previous one, so a training
example can only be processed position by position — O(n) sequential operations
that no amount of hardware can parallelize away. The constraint binds hardest at
long sequence lengths, where memory limits also prevent compensating by batching
more examples. Self-attention computes all pairwise position interactions
simultaneously, needing O(1) sequential operations, so the entire sequence is
processed in parallel during training. The Transformer is the bet that this is
not just an optimization but a sufficient replacement: recurrence can be dropped
entirely, and the resulting model still reached translation state of the art at
a fraction of prior training cost.

## Links

## Sources

- [[attention-is-all-you-need#^aiayn-03]]
- [[attention-is-all-you-need#^aiayn-18]]
- [[attention-is-all-you-need#^aiayn-01]]
