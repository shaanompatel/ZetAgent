---
type: zettel
concepts: [recurrence, state-space-model, selectivity, sequence-modeling]
created: 2026-06-22
kind: [synthesis, inference]
---

# Recurrent transition matrices form an expressiveness hierarchy: scalar decay → diagonal → low-rank → full

The update rule that carries memory forward in linear recurrent sequence models can be characterized by the structure of its transition matrix, and these structures form a hierarchy of expressiveness. At the simplest end, a scalar decay (α_t I) — as in Mamba2 — uniformly scales all dimensions equally; it has one degree of freedom per step. Diagonal transition matrices (as in selective SSMs with per-dimension Δ) allow different dimensions to decay at different rates; this is the Mamba architecture. Identity-plus-low-rank Householder matrices (I - β_t k_t k_t^T) — as in DeltaNet — allow content-selective updates along one direction in state space per step; rank-1 but targeted. Products of multiple Householder matrices — as in DeltaProduct (Siems et al., 2025) — allow updates along multiple directions simultaneously, approaching dense rank. Each step up the hierarchy increases the expressiveness of what state updates can be computed per token, but also increases compute cost and complicates the parallelization strategy. The RNN gating connection (from the Mamba kasten) sits at the scalar end: Mamba's Δ parameter is equivalent to per-dimension scalar decay, and the Theorem 1 proof shows that the limit N=1, diagonal A gives the standard gated RNN update. The Householder/delta-rule models extend this toward content-selective write — a form of targeted input-dependent gating that is more discriminating than scalar decay. This inference about the hierarchy is supported by the paper's comparisons but the hierarchy is not formally stated as such.

> agent inference: The expressiveness hierarchy (scalar → diagonal → low-rank → higher-rank) is my synthesis of the paper's comparison between Mamba2 (diagonal α_t I) and DeltaNet (identity-plus-low-rank), combined with the DeltaProduct reference (products of Householders), and the Mamba kasten's RNN-gating zettel. The paper makes the diagonal vs. low-rank comparison explicitly; the framing as a formal hierarchy with these four levels is my inference.

## Links

- extends [[rnn-gating-is-a-special-case-of-ssm-discretization]] — this zettel continues the analysis: that zettel established gating as the N=1 scalar/diagonal case of SSM discretization; this zettel places that case at the simplest end of a full hierarchy with DeltaNet's Householder at a higher level of expressiveness.
- generalizes [[gated-delta-rule-unifies-memory-erasure-and-targeted-write-as-orthogonal-axes]] — the gated delta rule is one instantiation (scalar decay + rank-1 Householder write) in the space this hierarchy describes; the hierarchy is the organizing abstraction that lets future papers attach their transition structures.
- supports [[long-range-retention-and-noise-filtering-are-conflicting-memory-requirements]] — the expressiveness hierarchy explains why some transitions are better at selective retention than others: low-rank Householder transitions are more expressive than scalar decay, allowing more targeted memory updates that can simultaneously address retention and filtering tradeoffs.

## Sources

- [[gdn#^gdn-16]]
- [[gdn#^gdn-17]]
- [[gdn#^gdn-44]]
- [[gdn#^gdn-51]]
- [[gdn#^gdn-52]]
