---
type: zettel
concepts: [self-attention, computational-complexity]
created: 2026-06-12
contradicted-by: []
---

# Attention cost scales quadratically with sequence length

Self-attention costs O(n²·d) per layer because every position attends to every
other, versus O(n·d²) for a recurrent layer. The trade is favorable exactly when
sequence length n is smaller than representation width d — true for
sentence-level translation with word-piece vocabularies — and unfavorable for
long sequences. The limitation is acknowledged at the architecture's birth: the
original authors already propose restricted (windowed) attention as future work,
accepting a worse O(n/r) path length to cut cost. The quadratic term is the
standing invitation that subsequent efficient-sequence-model work answers.

## Links

- extends [[attention-removes-the-sequential-bottleneck-of-recurrence]] — states the price of the parallelism win: sequential cost was traded for quadratic total cost.

## Sources

- [[attention-is-all-you-need#^aiayn-18]]
- [[attention-is-all-you-need#^aiayn-20]]
- [[attention-is-all-you-need#^aiayn-29]]
