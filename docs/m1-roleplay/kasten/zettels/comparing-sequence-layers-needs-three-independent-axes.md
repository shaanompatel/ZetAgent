---
type: zettel
concepts: [computational-complexity, parallelization, path-length]
created: 2026-06-12
kind: reframing
---

# Comparing sequence layers needs three independent axes

A sequence-processing layer cannot be ranked on a single number, because at least three distinct
properties trade against each other: total computation per layer, how much of that computation
can run in parallel (the minimum count of sequential steps), and the maximum path length a signal
travels between two positions. These are genuinely independent — a layer can win on one and lose
on another. Self-attention parallelizes fully (constant sequential steps) and links any two
positions in one hop, yet pays quadratically in sequence length; recurrence is cheap per step but
fully sequential with linear path length; convolution parallelizes but leaves distant positions
many hops apart. Collapsing these into a verdict like "attention is faster" discards exactly the
structure that explains when each layer is the right choice. The frame is the durable takeaway:
evaluate any new sequence layer on all three axes before comparing.

## Links

- extends [[shorter-signal-paths-make-long-range-dependencies-easier-to-learn]] — promotes the single path-length principle into a three-axis comparison frame, adding per-layer cost and parallelizability as co-equal criteria.

## Sources

- [[attention-is-all-you-need#^aiayn-18]]
- [[attention-is-all-you-need#^aiayn-19]]
