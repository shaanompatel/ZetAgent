---
type: zettel
concepts: [attention, path-length, parallelism, sequence-transduction]
created: 2026-06-15
kind: tension
---

# Self-attention's quadratic cost is the price of distance-invariance

Self-attention achieves O(1) path length between any two positions by computing compatibility between every pair of positions — an operation that costs O(n^2 · d) per layer, where n is sequence length and d is model dimension. This quadratic growth in n is a direct consequence of the distance-invariant design: to guarantee that every position can attend to every other, the architecture must examine every pair. Recurrent layers avoid this by enforcing sequential order (O(n · d^2) per layer, cheaper when n < d); convolutional layers avoid it via local receptive fields (O(k · n · d^2) per layer, cheaper for small kernel k). The paper acknowledges the tension directly: for very long sequences, attention can be restricted to a neighborhood of size r (reducing cost to O(r · n · d) but increasing path length to O(n/r)) as a possible mitigation, left to future work. Whether the full O(n^2) cost is worth the distance-invariance benefit depends on the task and sequence length regime; for typical machine translation sentence lengths, the trade is favorable.

## Links

- qualifies [[self-attention-connects-all-positions-in-constant-sequential-operations]] — constant path length is the benefit; quadratic per-layer cost is the price; this zettel names the cost without overturning the architectural advantage.
- qualifies [[content-addressing-trades-locality-for-distance-invariance]] — the trade of locality for distance-invariance has a computational cost component this zettel makes explicit.
- contextualizes [[distance-invariance-vs-locality-as-default-for-sequence-modeling-is-unresolved]] — the quadratic cost of full distance-invariance is one of the concrete grounds on which the tension between locality and distance-invariance is a real trade-off, not merely theoretical.

## Sources

- [[attention-is-all-you-need#^aiayn-33]]
- [[attention-is-all-you-need#^aiayn-35]]
