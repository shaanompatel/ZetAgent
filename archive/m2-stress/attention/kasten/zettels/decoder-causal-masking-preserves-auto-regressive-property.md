---
type: zettel
concepts: [attention, sequence-transduction, encoder-decoder]
created: 2026-06-16
kind: distilled
---

# Decoder causal masking preserves auto-regressive property

The Transformer decoder generates output auto-regressively: each output token is conditioned on all previously generated tokens. To enforce this during training — where all output positions are available simultaneously — the decoder's self-attention sub-layer applies causal masking: all positions corresponding to future outputs are set to −∞ before the softmax, making their attention weights effectively zero. Combined with output embeddings shifted right by one position, this ensures that the prediction for position i can only attend to outputs at positions less than i.

This is architecturally significant: the same decoder that processes outputs in parallel during training (a training-time efficiency gain over recurrent decoders) is constrained to behave as if it were generating sequentially. The masking is the mechanism that reconciles the training-time parallelism with the inference-time constraint that each output must not "see" future outputs. Without it, the model could cheat by attending to the ground-truth tokens it is being trained to predict.

## Links

- qualifies [[self-attention-connects-all-positions-in-constant-hops]] — the decoder's self-attention does not connect all positions; causal masking restricts it to left-context only, giving O(1) path length within the visible prefix but not across the full sequence.
- contextualizes [[attention-eliminates-training-sequentiality-but-not-inference-sequentiality]] — the masking mechanism is the concrete implementation that makes parallel training possible while preserving the sequential constraint needed at inference time.

- contextualized-by [[transformer-uses-attention-in-three-distinct-roles]] — masking applies specifically to one of the three attention roles (decoder self-attention); the three-roles zettel places causal masking in its structural context.

## Sources

- [[attention-is-all-you-need#^aiayn-13]]
- [[attention-is-all-you-need#^aiayn-22]]
