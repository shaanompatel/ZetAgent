---
type: zettel
concepts: [transformer-architecture, sequence-modeling]
created: 2026-06-18
kind: inference
---

# The Transformer architecture generalizes across structurally different tasks without architectural modification

The paper applies the same Transformer architecture to two qualitatively different tasks — machine translation (EN-DE, EN-FR) and English constituency parsing — achieving strong results on both with only hyperparameter adjustments (dropout, learning rate, beam size), no structural changes. Machine translation is a roughly length-preserving sequence-to-sequence task; constituency parsing produces outputs that are substantially longer than inputs and are constrained to valid parse tree structure. The Transformer succeeds on the parsing task despite these differences, achieving 92.7 F1 in the semi-supervised setting — better than most prior specialized parsers — with a 4-layer variant and minimal tuning effort. This provides early evidence that the attention-based architecture is genuinely task-agnostic: the mechanism of learning weighted positional dependencies is not specific to translation-like problems but applies wherever the relevant structure can be encoded as sequences.

> agent inference: The generalization from MT to parsing in 2017 prefigures the much stronger generalization shown in later work (image classification, protein folding, etc.). The key enabling property is that attention doesn't assume the modality or the structural constraints of the task — it learns them from the training signal.

## Links

- supports [[removing-recurrence-makes-sequence-order-an-explicit-design-choice]] — the task-agnosticism is partly a consequence of not having recurrence's sequential-locality bias baked in; a more general positional mechanism enables broader application.
- exemplifies [[attention-is-soft-content-addressable-memory]] — the cross-task generalization is consistent with attention being a domain-general content-retrieval mechanism that learns what to look up from the training signal rather than from architectural priors.

## Sources

- [[attention-is-all-you-need#^aiayn-05]]
- [[attention-is-all-you-need#^aiayn-71]]
- [[attention-is-all-you-need#^aiayn-72]]
- [[attention-is-all-you-need#^aiayn-73]]
- [[attention-is-all-you-need#^aiayn-75]]
