---
type: zettel
concepts: [transformer, residual-connections, layer-normalization]
created: 2026-07-08
kind: distilled
---

# The Transformer encoder and decoder are stacks of identical layers with residual connections and layer normalization

Both encoder and decoder consist of N=6 identical layers. Each layer contains sub-layers (in encoder: self-attention + feed-forward; in decoder: self-attention + encoder-decoder-attention + feed-forward). Around each sub-layer, residual connections and layer normalization are applied: output = LayerNorm(x + SubLayer(x)). This residual structure enables training of deep networks and allows gradients to flow directly across layers.

## Links

- contextualizes [[multi-head-attention-trades-dimensionality-for-parallelism]] — multi-head attention is instantiated within these stacked layers.
- contextualizes [[position-wise-feed-forward-applies-independently-per-position]] — FFN layers are the second sub-layer in each stack.
- contextualizes [[encoder-decoder-attention-lets-decoder-query-encoder-representations]] — encoder-decoder attention is the decoder's second sub-layer.
- contextualizes [[causal-masking-prevents-leftward-information-flow-in-decoder]] — the stacked layer structure is where masking applies.

## Sources

- [[attention-is-all-you-need#^aiayn-18]]
- [[attention-is-all-you-need#^aiayn-19]]
- [[attention-is-all-you-need#^aiayn-21]]
