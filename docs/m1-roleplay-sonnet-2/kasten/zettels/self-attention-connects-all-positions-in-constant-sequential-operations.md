---
type: zettel
concepts: [attention, path-length, parallelism, recurrence]
created: 2026-06-15
kind: distilled
---

# Self-attention connects all positions in constant sequential operations

A self-attention layer relates any two positions in a sequence to each other in O(1) sequential operations and O(1) maximum path length, regardless of how far apart those positions are. This is in contrast to recurrent layers, which require O(n) sequential operations to propagate information across n positions (because each hidden state depends on the previous), and convolutional layers, which require stacking O(n/k) layers (for kernel width k) to connect distant positions, giving O(log_k(n)) maximum path length for dilated convolutions. The constant path length of self-attention makes long-range dependency learning structurally easier: the signal between any two positions traverses only one layer rather than n steps. The cost of this constant path length is O(n^2 · d) per-layer complexity — each of the n positions computes compatibility against all other n positions — compared to O(n · d^2) for recurrent layers (which is cheaper when n < d, as is typical for word-piece sentence representations).

## Links

- supported-by [[removing-recurrence-makes-sequence-order-a-learned-representation-choice]] — the architectural reason attention achieves O(1) path length is that it has no recurrent order dependency; this zettel explains the mechanism this note takes as given.
- qualified-by [[self-attention-quadratic-cost-is-the-price-of-distance-invariance]] — constant path length comes at quadratic per-layer cost; this note describes the benefit, the other names the price paid.
- qualified-by [[decoder-causal-masking-converts-attention-into-autoregressive-generation]] — in the decoder, causal masking restricts attention to past positions, so O(1) path length is not preserved for decoder self-attention in the way it is for encoder self-attention.
- contextualized-by [[transformer-encoder-interleaves-attention-with-per-position-ffn]] — the encoder layer structure provides the architectural context in which constant-path-length self-attention is deployed.
- qualified-by [[distance-invariance-vs-locality-as-default-for-sequence-modeling-is-unresolved]] — the unresolved tension between distance-invariance and locality as defaults complicates how unambiguously the O(1) path length should be treated as a benefit.
- supports [[transformer-achieves-sota-translation-at-fraction-of-prior-training-cost]] — constant sequential operations per layer is the mechanism enabling the parallel training that makes lower training cost possible.

## Sources

- [[attention-is-all-you-need#^aiayn-11]]
- [[attention-is-all-you-need#^aiayn-32]]
- [[attention-is-all-you-need#^aiayn-33]]
- [[attention-is-all-you-need#^aiayn-34]]
