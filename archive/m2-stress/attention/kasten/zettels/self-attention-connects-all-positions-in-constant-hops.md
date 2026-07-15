---
type: zettel
concepts: [attention, path-length, recurrence, sequence-transduction]
created: 2026-06-16
kind: distilled
---

# Self-attention connects all positions in constant hops

In a self-attention layer, every position can directly attend to every other position in a single operation, so the maximum path length between any two positions is O(1). By contrast, a recurrent layer requires O(n) sequential operations to propagate a signal from position 1 to position n, because each step depends on the previous hidden state. Convolutional layers require O(log_k(n)) stacked layers (with dilated convolutions) or O(n/k) layers (with contiguous kernels) to connect all position pairs.

The path length matters because shorter paths make gradient flow easier during training and make long-range dependency learning more tractable. In translation tasks, many dependencies span long distances — subject-verb agreement, coreference — and a constant-path architecture is better suited to capture them than one with linear or logarithmic path growth.

This O(1) path length comes with a cost: per-layer computational complexity is O(n^2 · d) for self-attention vs. O(n · d^2) for recurrence, with the attention cost worse when n > d. For typical sentence-length tasks (n < d), self-attention wins on both path length and per-layer cost.

## Links

- supported-by [[removing-recurrence-makes-position-an-explicit-choice]] — eliminating recurrence is the architectural precondition that makes O(1) path length achievable; the two claims are jointly necessary to explain the Transformer's long-range dependency advantage.
- qualified-by [[attention-eliminates-training-sequentiality-but-not-inference-sequentiality]] — the O(1) path length and full parallelism hold during training; decoder inference remains sequential despite the constant path length within any single forward pass.

- contextualizes [[transformer-uses-attention-in-three-distinct-roles]] — the O(1) path-length claim holds for encoder self-attention (unmasked); the three-roles zettel provides the structural context that the decoder role has a different, masked connectivity.

- qualified-by [[decoder-causal-masking-preserves-auto-regressive-property]] — the decoder's causal masking restricts the connectivity this zettel claims; the constant-path claim holds only for unmasked (encoder) self-attention.

## Sources

- [[attention-is-all-you-need#^aiayn-08]]
- [[attention-is-all-you-need#^aiayn-29]]
- [[attention-is-all-you-need#^aiayn-30]]
- [[attention-is-all-you-need#^aiayn-31]]
- [[attention-is-all-you-need#^aiayn-32]]
