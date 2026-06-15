---
type: zettel
concepts: [attention, encoder-decoder, autoregressive-generation]
created: 2026-06-15
kind: distilled
---

# Transformer decoder adds cross-attention over encoder output

The Transformer decoder is a stack of N=6 layers, each with three sub-layers: masked self-attention (attending only to past decoder positions), cross-attention (attending over the full encoder output), and a position-wise FFN. The cross-attention sub-layer receives queries from the previous decoder layer and keys and values from the encoder's final output, allowing every decoder position to draw on the full encoded input representation when predicting each output token. This is the mechanism by which the decoder "reads" the encoded source: the encoder output is fixed once encoding is complete, and all decoder layers at all positions attend over it at each decoding step. The decoder thus combines two modes of attention: intra-sequence (masked self-attention among output tokens so far) and inter-sequence (cross-attention from output to input), which together implement the encoder-decoder conditional generation task.

## Links

- extends [[transformer-encoder-interleaves-attention-with-per-position-ffn]] — the decoder uses the same two-sublayer pattern (attention + FFN with residuals) as the encoder but adds a third cross-attention sublayer, so the encoder structure is a prerequisite to describing the decoder.
- exemplifies [[decoder-causal-masking-converts-attention-into-autoregressive-generation]] — the decoder is the architectural unit where causal masking is applied; this zettel describes the full decoder structure that makes autoregressive generation work.

## Sources

- [[attention-is-all-you-need#^aiayn-16]]
- [[attention-is-all-you-need#^aiayn-17]]
- [[attention-is-all-you-need#^aiayn-24]]
