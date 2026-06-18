---
type: zettel
concepts: [causal-masking, transformer-architecture, sequence-modeling]
created: 2026-06-18
kind: synthesis
---

# Causal masking in the Transformer decoder decouples parallel training from sequential inference

The Transformer decoder uses causal masking to enforce auto-regressive generation: during self-attention, positions are prevented from attending to subsequent positions by setting illegal attention scores to −∞ before softmax, which produces zero weight after the softmax. Combined with right-shifting output sequences by one position, this ensures predictions for position i depend only on positions less than i. The key consequence is a train/inference asymmetry: at training time, with teacher forcing (the ground-truth output sequence provided as input), all positions can be computed in parallel — masking enforces causality without forcing sequential computation. At inference time, generation remains sequential because each new token depends on previously generated tokens, which are only available one at a time. The causal mask is the device that makes this asymmetry possible: it allows the model to exploit full parallelism during training while behaving auto-regressively during decoding.

This asymmetry is a major practical advantage of the Transformer over recurrent decoders, which require O(n) sequential steps at both training and inference time.

## Links

- contextualizes [[self-attention-connects-all-positions-in-constant-hops]] — O(1) sequential operations in the decoder self-attention layer applies only at training time under teacher forcing; at inference, decoding is still sequential because each step requires the output of the previous step.
- contextualizes [[removing-recurrence-makes-sequence-order-an-explicit-design-choice]] — causal masking is the concrete mechanism by which the decoder enforces order without recurrence; it shows how positional order is re-injected into a permutation-agnostic architecture.

## Sources

- [[attention-is-all-you-need#^aiayn-21]]
- [[attention-is-all-you-need#^aiayn-22]]
- [[attention-is-all-you-need#^aiayn-23]]
- [[attention-is-all-you-need#^aiayn-35]]
