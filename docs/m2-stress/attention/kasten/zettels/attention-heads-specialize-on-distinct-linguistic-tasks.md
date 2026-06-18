---
type: zettel
concepts: [multi-head-attention, attention]
created: 2026-06-16
kind: distilled
---

# Attention heads specialize on distinct linguistic tasks in trained Transformers

In trained Transformer models for machine translation, individual attention heads in the encoder self-attention layers exhibit behaviors corresponding to distinct linguistic functions rather than performing undifferentiated attention. Visualization of attention weights in layer 5 of 6 shows: some heads track long-distance syntactic dependencies (e.g., multiple heads attend from a verb to its distant complement across a clause boundary); specific heads perform what appears to be anaphora resolution (attending from a pronoun sharply to its antecedent noun); different heads exhibit structurally distinct global patterns, with some showing broad distributional attention and others highly localized patterns.

This specialization is not designed in — it emerges from training on translation data. The scope condition here is important: this behavior is observed in trained translation models, and whether it generalizes to other architectures or tasks is not established by the evidence reported.

## Links

- supports [[multi-head-attention-enables-subspace-diversity]] — the observed specialization is direct empirical evidence that multi-head attention does in fact enable different heads to learn different relational aspects; it is not merely a theoretical capacity.

## Sources

- [[attention-is-all-you-need#^aiayn-35]]
- [[attention-is-all-you-need#^aiayn-51]]
- [[attention-is-all-you-need#^aiayn-52]]
- [[attention-is-all-you-need#^aiayn-53]]
