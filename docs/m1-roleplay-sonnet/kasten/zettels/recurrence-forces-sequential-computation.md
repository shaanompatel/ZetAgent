---
type: zettel
concepts: [recurrence, parallelism, sequence-transduction]
created: 2026-06-12
kind: distilled
---

# Recurrence forces sequential computation

Recurrent neural networks compute each hidden state h_t as a function of the previous hidden state h_{t-1} and the current input. This dependency chain means that a training example of length n requires n sequential steps to process — the computation at step t cannot begin until step t-1 is complete. The consequence is twofold: training cannot be parallelized across token positions within a single example, and memory constraints at long sequence lengths limit how many examples can be batched together. These are not engineering inconveniences but structural properties of any architecture defined by sequential state updates. Any model that achieves fully parallel sequence computation must abandon recurrence as its primary mechanism.

## Links

- extended-by [[dropping-recurrence-makes-position-a-learned-choice]] — removing recurrence eliminates this constraint but forces explicit treatment of what recurrence encoded implicitly (token order).
- extended-by [[self-attention-connects-all-positions-in-constant-hops]] — self-attention is one concrete mechanism that achieves O(1) sequential operations instead of O(n).
- extended-by [[transformer-achieves-sota-at-fraction-of-prior-training-cost]] — the training cost gap (roughly 50x) is the empirical magnitude of the sequential-computation tax that recurrence imposes.

## Sources

- [[attention-is-all-you-need#^aiayn-02]]
- [[attention-is-all-you-need#^aiayn-03]]
