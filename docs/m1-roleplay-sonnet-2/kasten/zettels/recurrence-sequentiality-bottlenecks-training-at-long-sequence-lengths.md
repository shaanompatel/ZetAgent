---
type: zettel
concepts: [recurrence, parallelism, sequence-transduction]
created: 2026-06-15
kind: distilled
---

# Recurrence sequentiality bottlenecks training at long sequence lengths

Recurrent neural networks compute hidden state h_t from h_{t-1} and the input at step t, which means each position in a sequence must be processed before the next can begin. This serializes computation across time steps: a sequence of length n requires n sequential passes, regardless of how many processors are available. The bottleneck is particularly acute at longer sequence lengths, where the sequential dependency chain grows and memory constraints limit the degree to which examples can be batched together. Prior work achieved some efficiency gains through factorization tricks and conditional computation, but these reduce constant factors without removing the O(n) sequential dependency. The constraint is architectural, not incidental: it is a direct consequence of how hidden states are defined in recurrent models. Training time for recurrent models therefore scales poorly with sequence length, limiting practical application to tasks where sequences are short relative to available memory.

## Links

- contextualizes [[removing-recurrence-makes-sequence-order-a-learned-representation-choice]] — the sequentiality bottleneck is the primary motivation for dropping recurrence; understanding it gives the "why" behind the architectural choice.
- contradicts [[transformer-achieves-sota-translation-at-fraction-of-prior-training-cost]] — the bottleneck of recurrence directly predicts worse training cost per quality unit than attention-only architectures; the Transformer results confirm this in practice.

## Sources

- [[attention-is-all-you-need#^aiayn-05]]
- [[attention-is-all-you-need#^aiayn-06]]
- [[attention-is-all-you-need#^aiayn-07]]
