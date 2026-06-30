---
type: zettel
concepts: [positional-encoding]
created: 2026-06-30
kind: distilled
---

# Sinusoidal positional encodings let relative position be expressed as a linear function of absolute position

Since an architecture with no recurrence or convolution has no inherent sense of token order,
position must be injected explicitly — by adding a positional encoding vector to each input
embedding. The Transformer's chosen encoding assigns each dimension a sinusoid (sine or cosine) at
a different frequency, with wavelengths forming a geometric progression. A property of sinusoids
that motivated this choice: for any fixed offset k, the encoding at position pos+k can be written
as a linear function of the encoding at position pos. The authors hypothesized this property would
make it easier for the model to learn to attend by relative position. Learned positional embeddings
were also tried and performed nearly identically to the sinusoidal version on the translation task
evaluated, but the sinusoidal form was kept because it may allow extrapolation to sequence lengths
longer than those seen in training — a claimed benefit the paper does not report directly testing.

## Links

- exemplifies [[recurrence-makes-sequence-order-an-architectural-given]] — this is the concrete positional-encoding scheme the Transformer uses to inject the order information recurrence used to provide for free.
- qualified-by [[selective-ssms-extrapolate-far-beyond-training-length-where-attention-fails]] — a later empirical test on a comparable task finds attention-based relative-position schemes, including extrapolation-targeted variants, fail well short of the large extrapolation factors selective state space models achieve, directly testing the benefit this note flags as untested.

## Sources

- [[attention-is-all-you-need#^aiayn-28]]
- [[attention-is-all-you-need#^aiayn-29]]
- [[attention-is-all-you-need#^aiayn-30]]
- [[attention-is-all-you-need#^aiayn-31]]
- [[attention-is-all-you-need#^aiayn-32]]
