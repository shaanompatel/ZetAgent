---
type: zettel
concepts: [attention, path-length, parallelism, sequence-transduction]
created: 2026-06-12
kind: tension
---

# Attention's path-length advantage is purchased at quadratic sequence-length cost

Self-attention achieves O(1) maximum path length between any two positions — a structural improvement over recurrence's O(n) — but the per-layer computational complexity is O(n^2 * d), because all pairwise interactions must be computed. Recurrence, by contrast, requires only O(n * d^2) per layer. These two properties are structurally linked: the completeness of pairwise interaction (what makes path length O(1)) is exactly what generates the quadratic term. You cannot have the path-length advantage without paying the quadratic cost, unless you restrict the attention (e.g., to a neighborhood of size r, yielding O(n/r) path length and O(r * n * d) complexity — but this abandons the full connectivity). For the sentence-length sequences of machine translation (n typically in the hundreds), the quadratic cost is manageable and n < d makes self-attention faster than recurrence per layer. For document-level or image-scale sequences (n in the tens of thousands), the quadratic cost becomes the primary limitation. The Transformer's dominance in NLP is partly an artifact of the regime: shorter sequences in the subword tokenization era.

## Links

- extends [[self-attention-connects-all-positions-in-constant-hops]] — the O(n^2) complexity is the structural cost of the O(1) path length; this note makes the tradeoff explicit.
- extends [[self-attention-is-faster-than-recurrence-when-n-less-than-d]] — the regime-dependence of self-attention's efficiency advantage is the same phenomenon seen from the complexity angle.
- extends [[attention-is-content-addressing]] — the quadratic cost is specifically the price of making content-addressing complete (every query is matched against every key); restricting the key set is how the cost is controlled.

## Sources

- [[attention-is-all-you-need#^aiayn-33]]
- [[attention-is-all-you-need#^aiayn-34]]
- [[attention-is-all-you-need#^aiayn-37]]
- [[attention-is-all-you-need#^aiayn-55]]
