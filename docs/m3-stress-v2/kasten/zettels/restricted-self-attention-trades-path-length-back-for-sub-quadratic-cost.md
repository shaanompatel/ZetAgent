---
type: zettel
concepts: [self-attention, path-length]
created: 2026-06-30
kind: distilled
---

# Restricting self-attention to a local neighborhood trades constant path length back for sub-quadratic cost

To handle very long sequences, self-attention could be restricted so each position only attends to
a neighborhood of size r around it, rather than every other position. This reduces per-layer
computational cost (no longer quadratic in full sequence length) at the cost of reintroducing a
position-dependent maximum path length of n/r between distant positions — partially undoing the
constant-path-length property that made unrestricted self-attention attractive in the first place.
The Transformer paper proposes this only as a direction for future work; it is not evaluated in the
paper itself.

## Links

- extends [[self-attention-trades-quadratic-cost-for-constant-path-length]] — names the specific proposed mitigation for that tradeoff's cost side, at the explicit price of giving back some of the path-length win.

## Sources

- [[attention-is-all-you-need#^aiayn-37]]
