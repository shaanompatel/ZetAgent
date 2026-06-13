---
type: zettel
concepts: [positional-encoding, recurrence, sequence-transduction]
created: 2026-06-12
kind: reframing
---

# Positional encoding converts position from architecture to representation

In recurrent networks, sequence order is not represented — it is the structure of computation itself: the recurrence ensures h_t always encodes a specific causal prefix. Convolutions similarly bake in locality via fixed-size receptive fields. In the Transformer, neither holds: the attention mechanism is permutation-equivariant by default (swapping two token positions with identical embeddings would produce identical outputs for each). Position must therefore be injected as explicit information added to token embeddings before any processing. This reframing has a significant consequence: position becomes a design parameter rather than an architectural constraint. The Transformer uses sinusoidal encodings; one could use learned embeddings, relative encodings, rotary encodings, or alibi biases — all are legitimate because position is now a representational input, not a structural commitment. This flexibility comes at the cost of correctness: a model can in principle ignore positional information, whereas a recurrent model cannot. But it also means the same attention machinery can be applied to any modality (images, audio, graphs) by designing an appropriate positional representation for that domain.

## Links

- extends [[dropping-recurrence-makes-position-a-learned-choice]] — this note makes the architectural consequence explicit: position goes from a structural invariant to a representational choice.
- extended-by [[sinusoidal-and-learned-positional-encodings-are-empirically-equivalent]] — the empirical interchangeability of positional encoding forms confirms position-as-representation is flexible.
- extended-by [[ffn-sublayers-are-position-wise-convolutions]] — the FFN's position-invariant transformation only makes sense because positional information is injected externally; the FFN design depends on the position-as-representation choice.

## Sources

- [[attention-is-all-you-need#^aiayn-29]]
- [[attention-is-all-you-need#^aiayn-30]]
- [[attention-is-all-you-need#^aiayn-31]]
