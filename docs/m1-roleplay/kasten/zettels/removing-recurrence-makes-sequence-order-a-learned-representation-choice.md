---
type: zettel
concepts: [recurrence, positional-encoding, attention, sequence-transduction]
created: 2026-06-15
kind: synthesis
---

# Removing recurrence makes sequence order a learned representation choice

In recurrent networks, sequence order is encoded structurally: the architecture enforces that hidden state h_t is computed from h_{t-1}, so temporal order is built into the computation graph and cannot be disabled. When recurrence is removed — as in the Transformer — there is no such structural constraint: the attention mechanism treats all positions as equally accessible without regard to their order. Order must therefore be supplied as a learned or designed representation added to the token embeddings. The Transformer does this via sinusoidal positional encodings. The consequence is a shift in what order-sensitivity means: instead of being an architectural given that applies uniformly and permanently, it becomes a representational choice that the model can learn to use or ignore on a per-layer, per-head basis. The ablation in the Transformer paper showing that sinusoidal and learned positional embeddings produce nearly identical results supports this: once order is representational rather than structural, any encoding that makes relative positions distinguishable is sufficient, and the model learns to exploit it.

## Links

- contextualizes [[content-addressing-trades-locality-for-distance-invariance]] — order-as-choice is the consequence of adopting content-addressing; this zettel supplies the architectural mechanism (what dropping recurrence actually does) that makes the trade concrete.
- supports [[self-attention-connects-all-positions-in-constant-sequential-operations]] — part of why attention achieves constant path length is that it has no recurrent order constraint forcing sequential processing; this zettel gives the architectural reason.
- contextualized-by [[sinusoidal-positional-encoding-enables-relative-position-attention]] — the specific mechanism by which the Transformer re-introduces order once recurrence is removed.
- generalizes [[decoder-causal-masking-converts-attention-into-autoregressive-generation]] — decoder causal masking is the concrete instance of enforcing order without recurrence; this note generalizes from that specific mechanism to the broader architectural principle.
- contextualized-by [[recurrence-sequentiality-bottlenecks-training-at-long-sequence-lengths]] — the sequentiality bottleneck of recurrence is the motivation for dropping it; this note explains why the recurrence-removal choice was worth making.
- supports [[transformer-achieves-sota-translation-at-fraction-of-prior-training-cost]] — enabling parallel training by removing the sequential recurrence constraint is a key mechanism behind the Transformer's lower training cost.
- supports [[self-attention-connects-all-positions-in-constant-sequential-operations]] — the absence of recurrent order dependency is part of the architectural reason attention can achieve O(1) sequential operations.

## Sources

- [[attention-is-all-you-need#^aiayn-05]]
- [[attention-is-all-you-need#^aiayn-28]]
- [[attention-is-all-you-need#^aiayn-29]]
- [[attention-is-all-you-need#^aiayn-31]]
- [[attention-is-all-you-need#^aiayn-48]]
