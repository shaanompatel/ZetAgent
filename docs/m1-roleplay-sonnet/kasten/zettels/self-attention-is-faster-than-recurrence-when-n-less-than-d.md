---
type: zettel
concepts: [attention, recurrence, parallelism, sequence-transduction]
created: 2026-06-12
kind: distilled
---

# Self-attention is faster than recurrence when sequence length is less than representation dimensionality

The per-layer computational complexity of a self-attention layer is O(n^2 * d), where n is the sequence length and d is the representation dimensionality. A recurrent layer's complexity is O(n * d^2). Self-attention is therefore cheaper per layer when n < d, and recurrence is cheaper when n > d. In practice, with modern word-piece and byte-pair subword tokenizations, sequence lengths in machine translation are typically shorter than the representation dimension (n < d), which is the common case the Transformer exploits. This is a contingent advantage: it holds for the regime where subword tokenization keeps sequences reasonably short, but attention becomes increasingly expensive as sequences grow, eventually crossing the point where recurrence would be cheaper. The paper notes that for very long sequences, restricting attention to a local neighborhood of size r recovers tractability at the cost of increased path length.

## Links

- extends [[self-attention-connects-all-positions-in-constant-hops]] — the parallelism advantage (O(1) sequential ops) combines with per-layer efficiency when n < d to make self-attention strictly dominant in the typical NLP regime.
- extended-by [[attention-path-length-advantage-costs-quadratic-sequence-complexity]] — the quadratic cost that makes self-attention regime-dependent is explored there; the two notes together frame the full efficiency tradeoff.

## Sources

- [[attention-is-all-you-need#^aiayn-34]]
- [[attention-is-all-you-need#^aiayn-36]]
- [[attention-is-all-you-need#^aiayn-37]]
