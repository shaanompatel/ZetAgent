---
type: zettel
concepts: [multi-head-attention, attention]
created: 2026-06-12
kind: distilled
---

# Attention heads specialize on distinct linguistic tasks

Qualitative analysis of attention weight patterns in the Transformer's encoder (layer 5 of 6) shows that individual attention heads appear to learn different linguistic functions. Some heads track long-distance syntactic dependencies (e.g., the verb "making" attending to its distant complement "more difficult"). Other heads appear to perform anaphora resolution (e.g., "its" attending sharply to "application" and "Law"). The visualization data (Figures 3–5) suggests heads are not interchangeable: different heads show clearly different attention patterns on the same input sentence. This is consistent with the multi-head design hypothesis — that projecting into different subspaces lets each head specialize independently. It is also consistent with the ablation finding that both too few (1) and too many (32) heads hurt quality compared to 8: the model needs enough heads to distribute linguistic tasks, but redundant heads provide diminishing returns or noise.

## Links

- extends [[multi-head-attention-enables-parallel-subspace-specialization]] — the qualitative visualization evidence is the empirical grounding for the specialization interpretation of multi-head attention.

## Sources

- [[attention-is-all-you-need#^aiayn-38]]
- [[attention-is-all-you-need#^aiayn-47]]
- [[attention-is-all-you-need#^aiayn-59]]
- [[attention-is-all-you-need#^aiayn-60]]
- [[attention-is-all-you-need#^aiayn-61]]
