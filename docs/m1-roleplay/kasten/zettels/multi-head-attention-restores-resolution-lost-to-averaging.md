---
type: zettel
concepts: [multi-head-attention, attention]
created: 2026-06-12
contradicted-by: []
---

# Multi-head attention restores resolution lost to averaging

A single attention head produces one weighted average over all positions, which
blurs together the different kinds of relations a position may hold (syntactic,
positional, semantic). Splitting attention into h heads, each operating in its
own lower-dimensional projected subspace, lets the model attend to several
distinct relations jointly at roughly the cost of one full-width head. The
ablation evidence is direct: one head costs about 0.9 BLEU, while too many heads
also degrades quality — resolution is recovered by a moderate number of
specialized lookups, not by maximizing head count.

## Links

- extends [[attention-is-a-soft-key-value-lookup]] — refines the lookup primitive into several parallel lookups in different subspaces, fixing the single-lookup averaging problem.

## Sources

- [[attention-is-all-you-need#^aiayn-05]]
- [[attention-is-all-you-need#^aiayn-13]]
- [[attention-is-all-you-need#^aiayn-27]]
