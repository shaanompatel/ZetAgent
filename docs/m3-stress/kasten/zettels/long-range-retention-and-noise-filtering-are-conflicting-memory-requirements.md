---
type: zettel
concepts: [context-compression, selectivity, recurrence, sequence-modeling]
created: 2026-06-22
kind: tension
---

# Long-range retention and noise filtering are conflicting requirements for bounded sequence memory

Bounded recurrent memory must simultaneously satisfy two requirements that pull in opposite directions. Long-range retention demands that a key-value association written many tokens ago remain retrievable at the current token — which means not forgetting it, i.e., keeping the state decay close to the identity. Noise filtering demands that irrelevant or superseded associations be cleared quickly to prevent memory collisions and confusion — which means applying strong decay to wash out accumulated content. These requirements are in genuine tension: any decay mechanism that clears noise also attenuates valid long-range associations; any design that preserves long-range associations accumulates noise. The S-NIAH benchmark cleanly dissociates the two: S-NIAH-1 (a single synthetic key-value pair in a minimal synthetic context) measures retention; S-NIAH-2/3 (a target pair buried in real-world essay noise) measures filtering. DeltaNet scores near-perfectly on S-NIAH-1 (no decay, so it retains the needle) but degrades on S-NIAH-2/3 (no erasure, so noise accumulates until the needle is buried). Mamba2 has the opposite profile: its uniform scalar decay clears noise well (S-NIAH-2/3) but forgets the long-range needle prematurely (S-NIAH-1 degrades past 2K). Gated DeltaNet is the only model that meaningfully addresses both, but at S-NIAH-1 it concedes some retention to achieve noise filtering. This is not a failure of these specific designs but a reflection of a real structural tradeoff in bounded memory: no single update rule simultaneously maximizes both properties without additional capacity or architecture complexity.

## Links

- exemplifies [[sequence-modeling-is-context-compression-under-a-capacity-constraint]] — the retention/filtering tension is a concrete instance of the compression dilemma: a bounded state that cannot selectively retain and forget based on content will fail on at least one of these requirements, demonstrating that capacity alone is insufficient without a good use policy.
- qualifies [[selective-ssms-match-transformer-quality-at-linear-time-complexity]] — Mamba's linear-time claim is qualified by this tension: the empirical gains from selectivity help, but bounded-state models still face the retention/filtering tradeoff that softmax attention avoids by storing the full KV cache.
- supports [[gated-delta-rule-unifies-memory-erasure-and-targeted-write-as-orthogonal-axes]] — the empirical dissociation between DeltaNet (delta rule, no gating) and Mamba2 (gating, no delta rule) on S-NIAH provides the evidence that the two axes of the gated delta rule are addressing distinct requirements.
- parallels [[lti-ssms-cannot-selectively-ignore-irrelevant-context]] — the noise filtering failure of DeltaNet (no decay) and the retention failure of Mamba2 (uniform decay) are two faces of the same problem the Mamba paper identified for LTI SSMs: content-blind dynamics cannot simultaneously serve diverse memory management needs.

- supported-by [[recurrent-transition-matrices-form-an-expressiveness-hierarchy]] — the hierarchy explains why some transitions are better at addressing the tension: low-rank Householder transitions (delta rule) are more expressive than scalar decay (Mamba2), allowing more targeted memory management that can better serve both retention and filtering.
- supported-by [[hybrid-linear-recurrence-and-local-attention-are-complementary-by-failure-modes]] — hybrid architectures provide an architectural resolution to the tension: by routing local retrieval to SWA, they relax the demand on the recurrent state to handle precise local recall, allowing the state to focus on long-range memory without being overwhelmed by local noise.

## Sources

- [[gdn#^gdn-25]]
- [[gdn#^gdn-26]]
- [[gdn#^gdn-27]]
- [[gdn#^gdn-28]]
- [[gdn#^gdn-29]]
