---
type: zettel
concepts: [self-attention, parallelism, sequence-modeling]
created: 2026-07-08
kind: distilled
---

# Self-attention removes the sequential bottleneck of recurrence

Recurrent neural networks must process sequence positions sequentially — the hidden state at position t depends on position t-1, preventing parallelization within a training example. This sequential constraint limits memory capacity at longer sequence lengths. Self-attention, by contrast, connects all positions in a single layer with constant (O(1)) sequential operations per layer, allowing full parallelization during training.

## Links

- generalizes [[path-length-predicts-learning-long-range-dependencies]] — constant O(1) path length between positions is why attention removes the RNN sequential bottleneck.
- contextualizes [[positional-encoding-converts-position-from-given-to-learned]] — removing recurrence removes implicit position information; explicit encoding is the compensating mechanism.
- extended-by [[multi-head-attention-trades-dimensionality-for-parallelism]] — multi-head attention instantiates and extends pure self-attention by splitting into parallel heads.
- supports [[transformer-generalizes-to-parsing-with-minimal-task-specific-tuning]] — successful application to parsing demonstrates the generality of pure attention.

## Sources

- [[attention-is-all-you-need#^aiayn-06]]
- [[attention-is-all-you-need#^aiayn-07]]
- [[attention-is-all-you-need#^aiayn-46]]
