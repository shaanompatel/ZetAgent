---
type: zettel
concepts: [positional-encoding, sequence-transduction]
created: 2026-06-12
kind: distilled
---

# Sinusoidal and learned positional encodings are empirically equivalent

The Transformer paper compared two approaches to positional encoding: fixed sinusoidal functions (PE_{pos,2i} = sin(pos/10000^{2i/d_model})) and learned positional embeddings. The ablation (Table 3, row E) found nearly identical results: both produced 4.92 perplexity and 25.7 BLEU on the English-to-German development set. Despite this equivalence, the sinusoidal version was chosen because it may allow extrapolation to sequence lengths longer than those seen during training — a property learned embeddings cannot guarantee since they have no defined values at positions beyond the training distribution. The equivalence result is evidence that the content of the positional signal matters less than its presence: the network can work with either representation of position equally well, and the choice is driven by engineering properties (extrapolation) rather than representational quality.

## Links

- extends [[positional-encoding-converts-position-from-architecture-to-representation]] — the empirical equivalence is strong evidence that position-as-representation is flexible and the specific form is not a tight constraint.
- extends [[dropping-recurrence-makes-position-a-learned-choice]] — "nearly identical results" confirms the shift to explicit positional representation is stable across reasonable design choices.

## Sources

- [[attention-is-all-you-need#^aiayn-32]]
- [[attention-is-all-you-need#^aiayn-62]]
