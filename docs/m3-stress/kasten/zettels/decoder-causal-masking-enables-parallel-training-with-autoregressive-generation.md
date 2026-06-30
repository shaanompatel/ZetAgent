---
type: zettel
concepts: [transformer, encoder-decoder, sequence-modeling]
created: 2026-06-22
kind: distilled
---

# Decoder causal masking enables parallel training while preserving autoregressive generation

The Transformer's decoder generates output tokens one at a time during inference, with each position depending only on previously generated tokens — the auto-regressive property. At training time, however, all target tokens are available simultaneously, enabling fully parallel computation. The mechanism that reconciles these two modes is causal masking in the decoder's self-attention sub-layer: attention weights for position i are set to −∞ for all positions j > i before the softmax, so they contribute zero to the output. Combined with the output sequence being offset by one position (the previous token is always the known input), this ensures that position i's representation can attend only to positions 0 through i−1. This means the entire target sequence can be processed in parallel during training, while each position sees only the information it would have at inference time. The result is a train-time/inference-time architectural asymmetry that is load-bearing for the Transformer's training efficiency: without masking, parallel training would leak future token information and make the model unable to generate autoregressively.

## Links

- supports [[removing-recurrence-makes-order-a-learned-representation]] — causal masking is the mechanism that makes parallel training possible after recurrence is removed; it directly enables the training efficiency benefit the synthesis zettel implies.
- contextualizes [[self-attention-achieves-constant-sequential-depth-at-quadratic-sequence-cost]] — the O(1) sequential depth during training is achieved in the decoder only because causal masking allows all positions to be processed in parallel; at inference, generation remains sequential.

- parallels [[ssm-train-inference-duality-parallels-transformer-causal-masking]] — the shared structure is the train-parallel/inference-sequential asymmetry: both SSMs (via algebraic recurrence-convolution duality) and the Transformer decoder (via causal masking) exploit the same pattern through entirely different mechanisms.
- parallels [[input-only-forget-gates-enable-parallel-training-of-linear-rnns]] — causal masking is the Transformer's mechanism for achieving parallel training despite causal dependency; input-only gates are the linear RNN's analogous mechanism; both convert sequential-seeming computation into a parallel-first form by a structural constraint that removes the offending dependency. — the recurrence-convolution duality of SSMs achieves the same train-parallel/inference-sequential asymmetry through an algebraic equivalence rather than through masking; this zettel is the Transformer's mechanism for what the connection zettel identifies as a shared architectural pattern.

## Sources

- [[attention-is-all-you-need#^aiayn-14]]
- [[attention-is-all-you-need#^aiayn-15]]
- [[attention-is-all-you-need#^aiayn-27]]
