---
type: zettel
concepts: [attention, path-length, sequence-modeling]
created: 2026-06-22
kind: inference
---

# The O(n²) cost of self-attention implicitly defines a research agenda

By choosing full self-attention — every position attends to every other — the Transformer trades away the O(n) path-length cost of recurrence for O(1) sequential depth, at the price of O(n²·d) per-layer complexity in sequence length. This tradeoff is workable for sentence-level tasks but becomes a structural bottleneck for longer contexts: documents, audio, genomics, or long code files. The Transformer paper acknowledges this and proposes restricting attention to a local neighborhood as future work. This brief acknowledgment is, in retrospect, the seed of an entire research direction: sparse attention, linear attention approximations, sliding-window attention, and state-space models all exist to recover the parallelism advantage of attention while avoiding the quadratic cost. The Transformer did not eliminate the efficiency problem that motivated it; it moved the bottleneck from sequential depth (recurrence's weakness) to sequence-length scaling (attention's weakness). This is an inference from the architecture's structure and its subsequent research impact, not a claim the paper makes.

> agent inference: The claim that this tradeoff implicitly defines a research agenda is drawn from the structure of the architecture and what is known about subsequent work; it is not stated in the paper. The paper only gestures at restricted attention as future work.

## Links

- extends [[self-attention-achieves-constant-sequential-depth-at-quadratic-sequence-cost]] — this zettel draws an inference about the structural implications of the O(n²) cost fact that the distilled zettel states; it continues along the same line but goes beyond what the source asserts.
- qualifies [[removing-recurrence-makes-order-a-learned-representation]] — the quadratic scaling cost complicates the story: removing recurrence gains parallelism but introduces a new bottleneck at long sequence lengths.

- qualified-by [[selective-ssms-match-transformer-quality-at-linear-time-complexity]] — Mamba is a partial answer to the research agenda this zettel names: it demonstrates that linear-time sequence modeling can match Transformer quality on language at up to ~1.3B parameters, showing the agenda is achievable in principle while leaving frontier-scale validation open.
- qualifies [[gated-delta-rule-unifies-memory-erasure-and-targeted-write-as-orthogonal-axes]] — GDN is another answer to the research agenda the quadratic-cost inference named: it demonstrates that linear-time models can recover both retrieval precision (delta rule) and memory management (gating) that prior linear models lacked, strengthening the linear-time case.
- contextualized-by [[hybrid-linear-recurrence-and-local-attention-are-complementary-by-failure-modes]] — the efficiency motivation for hybrids is grounded in this zettel's quadratic-cost fact: SWA is restricted to local windows precisely because unlimited attention would reimpose the quadratic cost that motivated the efficiency research agenda. — Mamba is a partial answer to the research agenda this zettel names: it matches Transformer++ quality on language at linear complexity up to ~1.3B parameters, demonstrating the agenda is achievable in principle, though frontier-scale validation remains open.

## Sources

- [[attention-is-all-you-need#^aiayn-39]]
- [[attention-is-all-you-need#^aiayn-40]]
- [[attention-is-all-you-need#^aiayn-43]]
