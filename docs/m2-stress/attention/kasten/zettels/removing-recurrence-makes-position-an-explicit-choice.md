---
type: zettel
concepts: [recurrence, positional-encoding, attention, sequence-transduction]
created: 2026-06-16
kind: synthesis
---

# Removing recurrence makes position an explicit choice

Recurrent sequence models encode position implicitly: the hidden state h_t is computed from h_{t-1} and the input at position t, so the model's representation of position is inseparable from its computation. No design choice is needed; position is an architectural given.

When recurrence is removed and replaced with attention, this implicit encoding vanishes. Attention has no inherent positional structure — any two positions are equally reachable by content match. To preserve sequence order, position must be injected explicitly, as positional encodings added to the input embeddings. The sinusoidal encodings used in the Transformer and learned positional embeddings perform nearly identically in ablation, which reveals something important: the specific scheme for representing position does not matter much. What matters is that position is represented at all.

This synthesis — implicit architectural given vs. explicit learned/designed representation — makes position a first-class modeling choice in the Transformer in a way it never was in RNNs. This opens the door to architectures that partially or selectively inject position, or that use different position representations for different sub-tasks.

## Links

- contextualizes [[attention-is-content-addressing]] — the reason position must be explicit is that attention is content-addressing, which is position-blind by construction.
- supports [[self-attention-connects-all-positions-in-constant-hops]] — eliminating recurrence is the precondition that makes O(1) path length possible; if recurrence were present, the sequential constraint would still exist even alongside attention.

## Sources

- [[attention-is-all-you-need#^aiayn-02]]
- [[attention-is-all-you-need#^aiayn-05]]
- [[attention-is-all-you-need#^aiayn-26]]
- [[attention-is-all-you-need#^aiayn-27]]
- [[attention-is-all-you-need#^aiayn-28]]
