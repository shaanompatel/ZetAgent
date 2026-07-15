---
type: zettel
concepts: [attention, path-length, sequence-modeling]
created: 2026-06-18
kind: tension
---

# Attention's quadratic cost trades off against its path-length advantage

Self-attention's O(1) maximum path length between positions — its primary advantage over recurrent models — comes at a computational cost that scales as O(n²·d) per layer, where n is sequence length and d is model dimension. Recurrent layers cost O(n·d²) per layer. These cross over when n ≈ d: for typical NLP sentence-length inputs with word-piece tokenization, n < d (e.g. n ≈ 50–200, d = 512 in the Transformer base model), so attention wins on both complexity and path length. But for long sequences, attention's quadratic cost becomes the bottleneck, and the paper's proposed solution — restricted attention attending only to a neighborhood of size r, reducing complexity to O(r·n·d) — recovers the locality bias of convolutional models and accepts path lengths of O(n/r). This is structurally the same trade-off recurrence makes at a different operating point.

The tension is real and unresolved in this paper: the architecture that achieves constant-hop connectivity cannot scale that property to arbitrary sequence lengths without either accepting quadratic costs or reintroducing locality constraints that compromise it.

## Links

- qualifies [[self-attention-connects-all-positions-in-constant-hops]] — the O(1) path length advantage is contingent on affordable O(n²·d) computation; at long enough sequences this trade-off flips.
- supports [[attention-and-recurrence-are-points-on-a-locality-reach-continuum]] — the restricted-attention fallback reproduces the locality/reach trade-off that recurrence embodies, suggesting the two are not categorically different.

## Sources

- [[attention-is-all-you-need#^aiayn-48]]
- [[attention-is-all-you-need#^aiayn-51]]
- [[attention-is-all-you-need#^aiayn-52]]
- [[attention-is-all-you-need#^aiayn-55]]
