---
type: zettel
concepts: [attention, feed-forward-network, transformer-architecture]
created: 2026-06-18
kind: synthesis
---

# The Transformer divides processing between global mixing (attention) and local transformation (FFN)

Each Transformer layer contains two functionally distinct sub-layers: multi-head self-attention handles cross-position mixing — it aggregates information from all positions, weighted by learned query-key compatibility — while the position-wise feed-forward network applies an identical transformation independently to each position, without any cross-position communication. The FFN (two linear transformations with ReLU, inner dimension d_ff=2048, input/output d_model=512) operates purely locally in the position sense: it is the same function applied at every position but carries no information across positions. This creates a clean architectural division of labor: attention is the global communication step; the FFN is the local computation step that processes what attention gathered. The pattern repeats N=6 times in both encoder and decoder.

This division also means the two sub-layers are not interchangeable: you cannot remove the FFN and add more attention heads to compensate, because more attention heads increase cross-position mixing capacity but do not add per-position processing capacity. The two roles are orthogonal.

## Links

- contextualizes [[self-attention-connects-all-positions-in-constant-hops]] — the O(1) path length describes only the attention sub-layer; the full per-layer processing alternates this global mixing with local FFN transformation.
- contextualizes [[multi-head-attention-achieves-subspace-diversity-at-constant-cost]] — the multi-head design governs the global mixing step; the FFN is a separate per-position processing step that multi-head design does not affect.

## Sources

- [[attention-is-all-you-need#^aiayn-36]]
- [[attention-is-all-you-need#^aiayn-37]]
- [[attention-is-all-you-need#^aiayn-38]]
- [[attention-is-all-you-need#^aiayn-19]]
