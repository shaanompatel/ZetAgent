---
type: zettel
concepts: [self-attention, path-length]
created: 2026-06-30
kind: connection
---

# A self-attention layer plus a point-wise feed-forward layer costs about the same as a separable convolution, but achieves a shorter maximum path length

Separable convolutions reduce a standard convolution's per-layer cost to roughly the cost of a
point-wise (1x1) operation across the channel dimension combined with a per-position operation —
and the Transformer's own feed-forward sub-layer is exactly a point-wise, fully-connected
transformation applied identically to every position. So a Transformer block (one self-attention
sub-layer plus one feed-forward sub-layer) lands at a computational complexity comparable to one
separable-convolution layer. But the two reach different maximum path lengths between positions: a
stack of dilated separable-convolution layers still needs O(log_k(n)) layers to connect distant
positions, while a single self-attention sub-layer already connects any two positions in one hop
(O(1) path length). So at roughly matched per-layer cost, the Transformer's design point dominates
the separable-convolution alternative on path length — the comparison the paper sets up between
convolutional and self-attention layers (Table 1) but does not state as a single direct
cost-for-cost comparison.

## Links

- supports [[self-attention-trades-quadratic-cost-for-constant-path-length]] — shows the constant-path-length side of that tradeoff is not merely "expensive but worth it" but actually matches a reasonable convolutional alternative on cost while beating it on path length.

## Sources

- [[attention-is-all-you-need#^aiayn-26]]
- [[attention-is-all-you-need#^aiayn-38]]
- [[attention-is-all-you-need#^aiayn-39]]
