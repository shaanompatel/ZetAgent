---
type: zettel
concepts: [positional-encoding, attention, recurrence]
created: 2026-06-12
kind: distilled
---

# Attention needs injected position information

Attention is permutation-invariant: a content-keyed lookup returns the same
result however its key–value pairs are ordered. Recurrence supplied token order
implicitly through the sequence of state updates; once recurrence is removed,
order must be injected explicitly — the Transformer sums positional encodings
into the input embeddings. The specific encoding matters less than its
presence: sinusoidal and learned variants perform nearly identically. The deeper
point is that dropping recurrence converts word order from an architectural
given into a representation choice.

## Links

- extends [[attention-is-a-soft-key-value-lookup]] — permutation-invariance is a direct consequence of retrieval by content rather than by position.
- extends [[attention-removes-the-sequential-bottleneck-of-recurrence]] — names a cost of removing recurrence: the order information recurrence provided for free must now be supplied explicitly.
- extended-by [[removing-recurrence-makes-sequence-order-a-learned-choice]] — that note generalizes explicit position-injection into the broader claim that order has become a tunable design variable.

## Sources

- [[attention-is-all-you-need#^aiayn-17]]
- [[attention-is-all-you-need#^aiayn-27]]
