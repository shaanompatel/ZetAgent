---
type: zettel
concepts: [positional-encoding, extrapolation]
created: 2026-07-08
kind: distilled
---

# Sinusoidal positional encodings allow extrapolation to sequences longer than training

Positional encodings using sinusoidal functions of different frequencies (forming a geometric progression in wavelength) allow the Transformer to extrapolate to sequence lengths longer than any seen during training. Learned positional embeddings, by contrast, have no natural extrapolation mechanism. Empirically, learned and sinusoidal encodings produce nearly identical results on training-length sequences, suggesting the extrapolation property is a free gain — better positional induction mechanism with no cost on held-out performance.

## Links

- extended-by [[positional-encoding-converts-position-from-given-to-learned]] — sinusoidal is one concrete instantiation of position encoding.

## Sources

- [[attention-is-all-you-need#^aiayn-43]]
- [[attention-is-all-you-need#^aiayn-44]]
- [[attention-is-all-you-need#^aiayn-45]]
- [[attention-is-all-you-need#^aiayn-68]]
