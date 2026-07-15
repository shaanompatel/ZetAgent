---
type: zettel
concepts: [positional-encoding, attention, sequence-transduction]
created: 2026-06-15
kind: distilled
---

# Sinusoidal positional encoding enables relative-position attention

The Transformer injects sequence-order information by adding sinusoidal positional encodings to token embeddings at the base of the encoder and decoder stacks. The encoding for position pos and dimension 2i is sin(pos/10000^(2i/d_model)), and for dimension 2i+1 is cos(pos/10000^(2i/d_model)), forming a geometric progression of frequencies. A key algebraic property: for any fixed offset k, the encoding PE(pos+k) can be expressed as a linear transformation of PE(pos), meaning the model can represent relative positions as linear combinations of absolute positional encodings. The paper hypothesizes this property enables the model to learn to attend by relative positions. The sinusoidal choice also has a potential generalization advantage over learned positional embeddings: the model may extrapolate to sequence lengths longer than those seen during training, since new positions are mapped to a deterministic function rather than an untrained parameter. Empirically, learned embeddings produced nearly identical translation quality, validating that what matters is distinguishability rather than the specific form.

## Links

- contextualizes [[removing-recurrence-makes-sequence-order-a-learned-representation-choice]] — sinusoidal PE is the specific mechanism by which the Transformer supplies the positional information that recurrence previously encoded for free; it makes the "learned choice" concrete.

## Sources

- [[attention-is-all-you-need#^aiayn-29]]
- [[attention-is-all-you-need#^aiayn-30]]
- [[attention-is-all-you-need#^aiayn-31]]
- [[attention-is-all-you-need#^aiayn-48]]
