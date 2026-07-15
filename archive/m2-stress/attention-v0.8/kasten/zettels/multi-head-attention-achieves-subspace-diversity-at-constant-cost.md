---
type: zettel
concepts: [attention, multi-head-attention]
created: 2026-06-18
kind: synthesis
---

# Multi-head attention achieves representational subspace diversity at constant computational cost

A single full-dimensional attention head averages over all positions, making it difficult to simultaneously attend to information from distinct representation subspaces — attending to syntax and semantics at once, for instance. Multi-head attention addresses this by running h attention heads in parallel, each projecting queries, keys, and values to a lower-dimensional subspace (d_k = d_v = d_model / h), then concatenating and re-projecting the results. With h=8 heads and d_model=512 (so d_k=d_v=64), each head's attention cost is reduced proportionally, making the total computation roughly equal to single-head full-dimensionality attention. The architecture thus trades one unconstrained attention for h specialized attentions at the same cost, gaining the ability to attend to structurally different aspects of the input in parallel. The Transformer's ablation confirms the design earns its keep: single-head attention (h=1) loses ~0.9 BLEU, and too many heads (h=32, d_k=16) also hurt (~0.4 BLEU drop), suggesting the per-head capacity needs to be meaningful — there is a genuine trade-off between head count and per-head expressive power.

## Links

- exemplifies [[attention-is-soft-content-addressable-memory]] — each head is a distinct content-addressable lookup operating in its own subspace; the multi-head mechanism multiplies the number of independent retrieval channels.
- qualified-by [[attention-head-specialization-evidence-is-anecdotal-not-systematic]] — the empirical motivation for diverse subspaces (heads learn distinct tasks) rests on visualization evidence that is suggestive but not systematically verified.
- contextualized-by [[transformer-ffn-and-attention-divide-local-and-global-processing]] — the multi-head design governs only the global mixing step; the per-position FFN is a separate processing step that multi-head design does not affect.

## Sources

- [[attention-is-all-you-need#^aiayn-31]]
- [[attention-is-all-you-need#^aiayn-32]]
- [[attention-is-all-you-need#^aiayn-33]]
- [[attention-is-all-you-need#^aiayn-34]]
- [[attention-is-all-you-need#^aiayn-66]]
