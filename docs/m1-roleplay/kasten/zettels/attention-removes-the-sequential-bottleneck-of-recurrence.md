---
type: zettel
concepts: [attention, recurrence, parallelization]
created: 2026-06-12
kind: distilled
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

- extended-by [[attention-cost-scales-quadratically-with-sequence-length]] — that note names the price of this parallelism win: sequential cost was traded for quadratic total cost.
- extended-by [[attention-needs-injected-position-information]] — that note adds a further cost of removing recurrence: word order, previously implicit, must now be supplied explicitly.

## Sources

- [[attention-is-all-you-need#^aiayn-03]]
- [[attention-is-all-you-need#^aiayn-18]]
- [[attention-is-all-you-need#^aiayn-01]]
