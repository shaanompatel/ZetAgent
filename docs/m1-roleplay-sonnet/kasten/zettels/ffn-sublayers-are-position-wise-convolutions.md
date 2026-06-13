---
type: zettel
concepts: [attention, sequence-transduction]
created: 2026-06-12
kind: reframing
---

# FFN sub-layers in the Transformer are position-wise convolutions with kernel size 1

Each Transformer layer contains, alongside its multi-head attention sub-layer, a fully connected feed-forward network (FFN) applied identically and separately to each position: FFN(x) = max(0, xW_1 + b_1)W_2 + b_2, with d_model=512 input/output and d_ff=2048 inner dimension. The paper notes this is equivalent to two convolutions with kernel size 1 — convolutions that share weights across positions but do not mix information between positions. This framing is useful because it clarifies the architectural division of labor: the attention sub-layer is responsible for all cross-position information mixing, while the FFN sub-layer applies the same nonlinear transformation to each position's representation independently. The attention does the routing; the FFN does the local computation. This is a clean separation that does not exist in recurrent or convolutional architectures, where the same operation handles both tasks.

## Links

- extends [[attention-is-content-addressing]] — the clean separation makes explicit that attention handles the content-based routing, while the FFN handles per-position transformation; together they replace recurrence's combined routing-and-computation.
- extends [[positional-encoding-converts-position-from-architecture-to-representation]] — the FFN's position-invariance (identical transformation at each position) only makes sense because positional information has already been injected externally; the two design choices are coupled.

## Sources

- [[attention-is-all-you-need#^aiayn-25]]
- [[attention-is-all-you-need#^aiayn-26]]
