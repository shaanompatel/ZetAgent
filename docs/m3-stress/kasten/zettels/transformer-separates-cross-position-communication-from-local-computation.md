---
type: zettel
concepts: [attention, transformer, sequence-modeling]
created: 2026-06-22
kind: synthesis
---

# The Transformer separates cross-position communication from local computation

Each layer in the Transformer encoder and decoder contains two structurally distinct sub-layers that do fundamentally different things. The attention sub-layer is relational: it mixes information across positions by computing weighted sums over all positions' representations, allowing any position to gather information from any other. The position-wise feed-forward sub-layer is non-relational: it applies the same two-layer network independently and identically to each position, with no information flow between positions. The result is a strict separation of concerns — attention handles cross-position communication, and the FFN handles local computation within each position's representation. This separation is not stated as a design principle in the paper, but it is structurally real: every layer first communicates (attention), then computes (FFN). This pattern cleanly decomposes what sequence processing requires into two orthogonal operations, and may be part of why the architecture generalizes: the FFN can specialize for position-local transformations while the attention layer handles the relational structure.

## Links

- contextualizes [[attention-is-content-addressing-over-key-value-memory]] — the communication/computation separation explains the architectural role of attention: it is the cross-position communication layer, not the local transformation layer.
- contextualizes [[multi-head-attention-enables-parallel-subspace-specialization]] — multi-head attention is the specific form that cross-position communication takes in the Transformer; this zettel provides the architectural frame.
- supports [[removing-recurrence-makes-order-a-learned-representation]] — the clean communication/computation separation is part of what makes recurrence removal viable: attention handles the relational work recurrence used to do, while FFN handles local computation.

- parallels [[hybrid-linear-recurrence-and-local-attention-are-complementary-by-failure-modes]] — hybrid linear-recurrence + SWA architectures make the same communication/computation partition as the Transformer's attention/FFN split, but at sequence scope rather than position scope: SWA handles local precision (analogous to FFN's local computation), linear recurrence handles long-range memory (analogous to attention's cross-position communication).

## Sources

- [[attention-is-all-you-need#^aiayn-17]]
- [[attention-is-all-you-need#^aiayn-27]]
- [[attention-is-all-you-need#^aiayn-28]]
- [[attention-is-all-you-need#^aiayn-29]]
- [[attention-is-all-you-need#^aiayn-30]]
