---
type: zettel
concepts: [attention, content-addressing]
created: 2026-06-15
kind: synthesis
---

# Multi-head attention recovers subspace diversity lost by single-head averaging

A single attention head computes one weighted average over value representations — the weights are determined by a single compatibility function operating in one representation space. When multiple distinct types of information coexist (syntactic structure, semantic content, long-range referents), a single soft average necessarily blends these into one mixture, suppressing the cleaner signal each type would give if attended to separately. Multi-head attention addresses this by projecting queries, keys, and values into h distinct learned subspaces (h=8 in the base Transformer, with d_k = d_v = d_model/h = 64), performing attention independently in each, and concatenating the outputs. Each head can specialize to a different aspect of the content-addressable lookup. The empirical evidence that this works: single-head attention (h=1, with computation kept constant) is 0.9 BLEU worse than h=8 on WMT 2014 EN-DE, and attention visualization shows that individual heads in practice do learn to attend to linguistically distinct relationship types (anaphora, syntactic dependencies, etc.).

## Links

- extends [[attention-is-content-addressing]] — multi-head attention is the same content-addressable lookup, replicated in parallel learned subspaces to recover the representation diversity that a single soft average loses.
- supported-by [[attention-heads-specialize-on-distinct-linguistic-tasks-in-transformer-encoder]] — the empirical finding that heads do in fact learn distinct tasks provides evidence that the diversity recovered is real, not just theoretical.

## Sources

- [[attention-is-all-you-need#^aiayn-22]]
- [[attention-is-all-you-need#^aiayn-23]]
- [[attention-is-all-you-need#^aiayn-45]]
