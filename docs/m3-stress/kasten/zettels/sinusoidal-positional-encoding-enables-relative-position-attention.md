---
type: zettel
concepts: [positional-encoding, attention, transformer]
created: 2026-06-22
kind: distilled
---

# Sinusoidal positional encodings are chosen for relative-position linearity

The Transformer uses sinusoidal functions at different frequencies to encode token positions: for position pos and encoding dimension index i, the encoding is sin(pos/10000^(2i/d_model)) for even dimensions and cosine for odd. The key property motivating this choice over learned embeddings is that for any fixed offset k, the encoding at position pos+k can be expressed as a linear function of the encoding at position pos. This means a model trained on sinusoidal encodings could, in principle, learn to attend by relative offset rather than absolute position — which should generalize better to sequence lengths not seen in training. In practice, the Transformer paper reports that learned positional embeddings produced nearly identical results on the English-German translation task, suggesting the relative-position linearity property may not be actively exploited by the trained model, or that the model finds equivalent representations regardless. Sinusoidal encodings were chosen over learned ones primarily because of their potential for length extrapolation, not because of demonstrated performance advantage.

## Links

- exemplifies [[removing-recurrence-makes-order-a-learned-representation]] — sinusoidal PE is the concrete mechanism that fills the positional slot vacated by recurrence; this zettel is an instance of the general design choice the synthesis zettel names.

## Sources

- [[attention-is-all-you-need#^aiayn-33]]
- [[attention-is-all-you-need#^aiayn-34]]
- [[attention-is-all-you-need#^aiayn-35]]
- [[attention-is-all-you-need#^aiayn-36]]
- [[attention-is-all-you-need#^aiayn-37]]
