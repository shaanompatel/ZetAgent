---
type: zettel
concepts: [attention, encoder-decoder, cross-attention]
created: 2026-07-08
kind: distilled
---

# Encoder-decoder attention enables decoder to attend over encoder output while generating

The Transformer decoder contains multi-head attention layers that perform cross-attention: queries come from the decoder's previous layer while keys and values come from the encoder's output. This allows each decoder position to attend over all encoder positions, creating a content-based retrieval mechanism that connects input and output. This mirrors the structure of encoder-decoder attention in traditional sequence-to-sequence models but enables direct all-to-all attention over input, removing the sequential bottleneck.

## Links

- contextualized-by [[transformer-uses-stacked-identical-layers-with-residuals-and-normalization]] — encoder-decoder attention is the decoder's second sub-layer.
- qualifies [[causal-masking-prevents-leftward-information-flow-in-decoder]] — encoder-decoder attention does not use masking (unlike decoder self-attention).

## Sources

- [[attention-is-all-you-need#^aiayn-34]]
