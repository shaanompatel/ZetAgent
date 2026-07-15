---
type: zettel
concepts: [autoregressive, masking, decoder]
created: 2026-07-08
kind: distilled
---

# Causal masking prevents leftward information flow in decoder attention to preserve auto-regressive property

During decoding, the model generates output tokens sequentially, one at a time. Self-attention in the decoder is modified with causal masking (setting attention weights to -∞ for future positions) to ensure each position can attend only to known previous outputs and not to tokens that haven't been generated yet. This preserves the auto-regressive property required for valid sequence generation, ensuring predictions depend only on prior outputs.

## Links

- qualified-by [[encoder-decoder-attention-lets-decoder-query-encoder-representations]] — decoder self-attention uses masking while encoder-decoder attention does not; masking is needed to preserve auto-regression.
- contextualized-by [[transformer-uses-stacked-identical-layers-with-residuals-and-normalization]] — masking is a decoder-specific modification to the standard self-attention sub-layer.

## Sources

- [[attention-is-all-you-need#^aiayn-20]]
