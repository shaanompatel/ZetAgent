---
type: zettel
concepts: [positional-encoding, sequence-order]
created: 2026-06-18
kind: tension
---

# The sinusoidal positional encoding extrapolation claim is an untested hypothesis in this paper

The Transformer uses sinusoidal positional encodings (sum of sine and cosine functions at geometrically spaced frequencies) rather than learned positional embeddings, and the choice is explicitly justified by the hypothesis that sinusoidal encodings may allow the model to extrapolate to sequence lengths longer than those seen during training. The reasoning is that PE(pos+k) can be expressed as a linear function of PE(pos) for any fixed offset k, which the authors argue supports relative-position reasoning at unseen absolute positions. However, the paper's ablation (Table 3, row E) only compares sinusoidal against learned positional embeddings *on the same length distribution* used for training. No experiment in this paper evaluates whether sinusoidal encodings actually generalize to longer sequences; the extrapolation claim is a motivation for the choice, not a demonstrated result.

This matters because the extrapolation property is a significant claimed advantage for sinusoidal encodings over learned ones — if it does not hold empirically, the sinusoidal choice is essentially arbitrary at train-distribution lengths.

## Links

- qualifies [[removing-recurrence-makes-sequence-order-an-explicit-design-choice]] — one of the claimed advantages of explicit positional encoding (sinusoidal extrapolation) over recurrent order representation is supported only by hypothesis in this paper, weakening the argument that the design space is clearly better.

## Sources

- [[attention-is-all-you-need#^aiayn-43]]
- [[attention-is-all-you-need#^aiayn-44]]
- [[attention-is-all-you-need#^aiayn-45]]
- [[attention-is-all-you-need#^aiayn-46]]
- [[attention-is-all-you-need#^aiayn-69]]
