---
type: zettel
concepts: [recurrence, positional-encoding, inductive-bias]
created: 2026-06-12
kind: synthesis
---

# Removing recurrence makes sequence order a learned choice

In a recurrent model, token order is baked into the architecture: states are computed in
sequence, so position is carried implicitly by *when* each token is processed. An attention-only
model has no such ordering — it sees an unordered set of vectors — so order stops being a
structural given and becomes an explicit input the designer chooses how to represent. The
evidence that it has become a free design variable rather than a fixed property is that
qualitatively different encodings work about equally well: fixed sinusoids and fully learned
position embeddings reach nearly the same quality, and the sinusoidal form can even be pushed to
generalize past training lengths. The deeper consequence is that an inductive bias which used to
be welded into the computation is now a swappable, tunable part of the representation.

## Links

- extends [[attention-needs-injected-position-information]] — generalizes the bare fact that position must be injected into the claim that order has become a tunable design variable, evidenced by encoding-choice invariance.

## Sources

- [[attention-is-all-you-need#^aiayn-03]]
- [[attention-is-all-you-need#^aiayn-17]]
- [[attention-is-all-you-need#^aiayn-27]]
