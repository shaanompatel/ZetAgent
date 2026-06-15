---
type: zettel
concepts: [attention]
created: 2026-06-15
kind: distilled
---

# Attention heads specialize on distinct linguistic tasks in Transformer encoder

In the Transformer encoder trained for machine translation, individual attention heads in later layers (layer 5 of 6) exhibit behavior that appears tied to specific linguistic structure rather than attending diffusely. Visualizations show: some heads attend to long-distance syntactic dependencies (e.g., connecting a verb to distant parts of the same clause); other heads are apparently involved in anaphora resolution (e.g., the pronoun "its" attending sharply to its antecedent noun); other heads show global broad-attention patterns or strong locality patterns. Different heads clearly learn to perform different tasks. This specialization emerges without explicit linguistic supervision — it arises from optimizing the translation objective alone. The finding is a side-benefit of multi-head attention: the architecture creates conditions for specialization, and the training objective apparently drives the model to exploit it. The observation is exploratory (from attention visualizations on specific examples), not a quantitative measurement; treating it as a strong claim about linguistic structure would overstate what the evidence shows.

## Links

- supports [[multi-head-attention-recovers-subspace-diversity-lost-by-single-head-averaging]] — the observed specialization of heads is empirical evidence that the diversity multi-head attention is designed to recover does in fact emerge.

## Sources

- [[attention-is-all-you-need#^aiayn-37]]
- [[attention-is-all-you-need#^aiayn-51]]
- [[attention-is-all-you-need#^aiayn-52]]
- [[attention-is-all-you-need#^aiayn-53]]
