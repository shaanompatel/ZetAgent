---
type: zettel
concepts: [self-attention, path-length, long-range-dependencies]
created: 2026-06-12
kind: distilled
---

# Self-attention connects all positions in constant hops

A self-attention layer links every pair of positions directly, so the maximum
path length between any two positions is O(1) — against O(n) for recurrence,
O(log n) for dilated convolution stacks, and O(n/r) for attention restricted to
a window of size r. Given the path-length principle, this is the learnability
argument for attention: long-range dependencies never have to survive a long
chain of intermediate steps. Note this is a distinct advantage from
parallelization — a layer could be parallel but still leave distant positions
many hops apart, as convolution does.

## Links

- prerequisite [[shorter-signal-paths-make-long-range-dependencies-easier-to-learn]] — the constant-hop fact only carries significance given the principle that path length governs learnability.
- instance-of [[content-addressing-trades-locality-for-distance-invariance]] — constant-hop connectivity is the concrete payoff of the distance-invariance that tradeoff describes.

## Sources

- [[attention-is-all-you-need#^aiayn-18]]
- [[attention-is-all-you-need#^aiayn-05]]
