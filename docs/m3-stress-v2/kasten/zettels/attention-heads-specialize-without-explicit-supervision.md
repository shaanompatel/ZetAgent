---
type: zettel
concepts: [multi-head-attention, interpretability]
created: 2026-06-30
kind: distilled
---

# Individual attention heads learn to specialize in distinct linguistic roles without being explicitly trained to do so

Inspecting attention distributions from a trained Transformer's encoder self-attention shows that
different heads, operating on the same input sentence, attend in visibly different patterns: some
heads follow long-distance syntactic dependencies (e.g. connecting a verb to a distant word that
completes its phrase in a single hop), others track anaphora (attending from a pronoun back to the
noun it refers to), and others show behavior tied to sentence structure more generally. None of
this role division is built into the architecture or supervised during training — multi-head
attention only provides the capacity for heads to differ, not a target for what each head should
learn. The specialization is an emergent property of training, observed after the fact through
visualization, not a designed-in mechanism.

## Links

- supported-by [[multi-head-attention-recovers-diversity-lost-to-averaging]] — the architectural room for heads to attend differently is what makes this emergent specialization possible.

## Sources

- [[attention-is-all-you-need#^aiayn-40]]
- [[attention-is-all-you-need#^aiayn-60]]
- [[attention-is-all-you-need#^aiayn-61]]
- [[attention-is-all-you-need#^aiayn-62]]
- [[attention-is-all-you-need#^aiayn-63]]
