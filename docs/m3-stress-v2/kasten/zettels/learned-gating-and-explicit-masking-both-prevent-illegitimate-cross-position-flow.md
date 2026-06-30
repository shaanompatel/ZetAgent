---
type: zettel
concepts: [selectivity, decoder-masking]
created: 2026-06-30
kind: connection
---

# Causal masking and selective state resetting solve the same boundary problem with structurally different mechanisms

When a sequence model must prevent information from one logical segment leaking into another — a decoder predicting position i must not see positions at or after i; independent sequences packed together for training efficiency must not bleed into each other — two different mechanisms can enforce the boundary. An attention-based model does it structurally and explicitly: a mask zeroes out the illegitimate connections before the softmax, applied uniformly the same way regardless of content, fixed at the architecture level for every input. A selective state-space model does it through a single learned, input-dependent parameter instead: when that parameter signals "reset," the model discards its accumulated state and starts fresh from the current input, a decision the model makes per step based on what it has learned to recognize as a boundary, not a structural rule imposed from outside. Both achieve the same outcome — preventing one segment's information from contaminating another's — but one is an explicit external constraint applied to every input alike, while the other is a learned, content-sensitive behavior the model can in principle apply or withhold per instance.

## Links

- parallels [[masked-self-attention-preserves-decoders-autoregressive-property]] — both notes describe a mechanism solving the same illegitimate-information-flow problem; this note's contribution is naming the structurally different (explicit-mask vs. learned-gate) way a different architecture family solves it.

## Sources

- [[mambda#^mamba-57]]
- [[mambda#^mamba-58]]
- [[mambda#^mamba-59]]
