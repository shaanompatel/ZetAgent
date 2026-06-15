---
type: zettel
concepts: [attention, autoregressive-generation, encoder-decoder]
created: 2026-06-15
kind: synthesis
---

# Decoder causal masking converts attention into autoregressive generation

The Transformer decoder uses the same attention mechanism as the encoder but applies a masking operation that prevents any position from attending to subsequent positions — illegal connections are set to −∞ before the softmax, producing zero weight. This transforms an architecture that is inherently position-agnostic (attention treats all positions as equally accessible) into one that enforces a strict left-to-right dependency during training. Combined with offsetting output embeddings by one position, causal masking ensures that the predicted distribution for position i is conditioned only on known outputs at positions less than i. The design creates an important train-time / inference-time asymmetry: during training, all target positions can be processed in parallel (since the mask, not sequential computation, enforces the left-to-right constraint); during inference, generation must be sequential because each new token is conditioned on previously generated tokens. The parallelism benefit of the Transformer is thus fully realized only at training time.

## Links

- exemplifies [[removing-recurrence-makes-sequence-order-a-learned-representation-choice]] — causal masking is the mechanism by which the decoder enforces order without recurrence; it is the concrete instance of how attention-only architectures can implement order constraints representationally rather than architecturally.
- qualifies [[self-attention-connects-all-positions-in-constant-sequential-operations]] — in the decoder, attention does not connect all positions freely; the causal mask restricts it to past positions, so the O(1) path-length advantage holds only for encoder self-attention and cross-attention.
- generalizes [[transformer-decoder-adds-cross-attention-over-encoder-output]] — the decoder is the concrete architectural unit where causal masking is implemented; this note generalizes from that structure to the broader claim about what masking does to the attention mechanism.

## Sources

- [[attention-is-all-you-need#^aiayn-17]]
- [[attention-is-all-you-need#^aiayn-24]]
