---
type: zettel
concepts: [content-addressing, distance-invariance, attention]
created: 2026-06-12
kind: reframing
---

# Content-addressing trades locality for distance-invariance

When a mechanism retrieves information by content match rather than by position, every element
becomes equidistant from every other: the cost and difficulty of relating two elements no longer
depend on how far apart they sit in the sequence. This distance-invariance is the source of
attention's signature strengths — constant-length paths between any two positions, indifference
to long-range gaps. But it is a *trade*, not a free win: discarding position also discards
locality, the assumption (which recurrence and convolution exploit) that nearby elements are
specially related. The architecture must then pay locality back two ways — by re-injecting
position as an explicit signal, and by accepting that "relate everything to everything" costs
quadratically in the number of elements. Framed this way, the design choice generalizes beyond
attention: any content-addressed mechanism faces the same locality-for-invariance bargain.

> agent inference: the "locality vs. distance-invariance" framing is the agent's abstraction
> over the paper's separate observations about path length, cost, and position injection; the
> paper does not state the tradeoff in these terms.

## Links

- extends [[attention-is-a-soft-key-value-lookup]] — reframes the content-keyed lookup as a tradeoff, making explicit the locality it gives up to gain distance-invariance.
- generalizes [[self-attention-connects-all-positions-in-constant-hops]] — constant-hop connectivity is one concrete payoff of the distance-invariance this tradeoff describes.

## Sources

- [[attention-is-all-you-need#^aiayn-10]]
- [[attention-is-all-you-need#^aiayn-05]]
- [[attention-is-all-you-need#^aiayn-18]]
- [[attention-is-all-you-need#^aiayn-20]]
