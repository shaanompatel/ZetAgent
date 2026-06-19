---
type: zettel
concepts: [sequence-compression, recurrent-model, attention]
created: 2026-06-18
kind: reframing
---

# Sequence modeling is context compression under a capacity constraint

Every sequence model faces the same fundamental tradeoff: how well it can compress prior context into a finite state. Recurrent models are efficient because they maintain a fixed-size hidden state — constant memory, constant cost per step — but their effectiveness is bounded by how much context that state can encode. Attention-based models (Transformers) sidestep compression entirely, storing every prior token in the key-value cache and reading from it directly; this achieves lossless context retention but at linear memory cost and quadratic compute cost in sequence length. The tradeoff is not architectural preference but a compression-losslessness spectrum: recurrence is a lossy compressor with constant overhead; attention is a lossless store with growing overhead. What makes a recurrent model effective, then, is not the recurrence per se but the quality of its compression — how much relevant context survives in its finite state.

## Links

- qualified-by [[selectivity-makes-larger-state-dimension-useful]] — effective compression capacity depends on selectivity, not just nominal state size N; the compression-capacity bound is tighter than N alone implies.
- generalizes [[ssm-b-and-c-parameters-implement-content-addressed-state-write-and-read]] — the B/C selective write-read mechanism is a concrete instance of the compression decision; the compression framing is the abstract principle that B/C exemplifies.
- qualified-by [[content-based-recurrence-extrapolates-to-unseen-lengths-where-positional-attention-fails]] — the induction-head result complicates the pure efficiency framing: recurrent compression is not just cheaper, it is qualitatively more length-robust on algorithmic tasks.
- generalizes [[selective-ssm-inference-uses-constant-memory-independent-of-sequence-length]] — the D×N fixed hidden state is a concrete instance of the compression tradeoff: total lossy compression at constant cost; the reframing here is the abstract principle organizing that instance.

## Sources

- [[mambda#^mam-22]]
- [[mambda#^mam-23]]
