---
type: zettel
concepts: [attention, encoder-decoder, residual-connection, layer-normalization]
created: 2026-06-15
kind: distilled
---

# Transformer encoder interleaves attention with per-position feed-forward layers

Each of the Transformer encoder's N=6 identical layers contains two sub-layers: a multi-head self-attention mechanism and a position-wise feed-forward network (FFN). The FFN consists of two linear transformations with a ReLU in between — FFN(x) = max(0, xW_1 + b_1)W_2 + b_2 — with input and output dimension d_model=512 and inner dimension d_ff=2048. It is applied identically to each position but with different parameters per layer. The same linear transformations apply across all positions within one layer, which is equivalent to two 1×1 convolutions. A residual connection wraps each sub-layer — the output is LayerNorm(x + Sublayer(x)) — stabilizing gradients in the 12-sublayer-deep stack (N=6 layers × 2 sub-layers). All sub-layers and embeddings produce d_model=512 outputs to keep residual connections compatible. The alternation of attention (which mixes information across positions) with FFN (which processes each position independently) is the basic computational unit of the Transformer.

## Links

- contextualizes [[self-attention-connects-all-positions-in-constant-sequential-operations]] — the encoder's attention sub-layer is where constant-path-length cross-position mixing happens; this zettel provides the full layer context in which that operation sits.
- extended-by [[transformer-decoder-adds-cross-attention-over-encoder-output]] — the decoder extends this encoder pattern by adding a cross-attention sub-layer between the masked self-attention and FFN sub-layers.

## Sources

- [[attention-is-all-you-need#^aiayn-15]]
- [[attention-is-all-you-need#^aiayn-25]]
- [[attention-is-all-you-need#^aiayn-26]]
