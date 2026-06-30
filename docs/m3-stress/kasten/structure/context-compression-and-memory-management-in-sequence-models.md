---
type: structure
prompted-by: "brain/log/2026-06-22-2.md — cluster observation: 7 zettels around context-compression across Transformer and Mamba papers; brain/log/2026-06-22-3.md — cluster confirmed and deepened by GDN paper (4 additional zettels, all centering on bounded-state memory management); brain/log/2026-06-22-4.md — cluster extended by mamba-study empirical study: 4 new zettels on SSM in-context retrieval limits and hybrid architecture results; brain/log/2026-06-22-5.md — cluster further extended by Nemotron 3 Super: 2 new zettels on SSM state quantization and output fragility, plus LatentMoE and MTP as new instances of compression principle"
created: 2026-06-22
---

# Context compression and memory management in sequence models

All sequence models must compress past context into some representation for prediction. The zettels in this cluster explore the compression principle, its costs, the failure modes of bounded state, and the mechanisms various architectures use to manage those tradeoffs. This cluster spans all five ingested papers (Transformer, Mamba, GDN, mamba-study, Nemotron 3 Super) and is the kasten's primary cross-architecture unification thread.

- [[sequence-modeling-is-context-compression-under-a-capacity-constraint]] — the organizing principle: every sequence model is solving the same compression problem at different points on the capacity-efficiency curve.
- [[ssm-state-and-kv-cache-are-the-same-memory-tradeoff]] — the two extreme endpoints: KV cache (zero compression) and SSM state (full compression), seen in the same kasten.
- [[attention-is-content-addressing-over-key-value-memory]] — what zero-compression looks like: content-addressed retrieval without capacity limits, at O(n²) cost.
- [[lti-ssms-cannot-selectively-ignore-irrelevant-context]] — the canonical failure of full compression without selectivity: noise accumulation in fixed-dynamics state.
- [[selectivity-makes-larger-state-dimension-useful]] — the key insight: capacity without selective use does not improve compression quality.
- [[linear-attention-memory-collisions-arise-when-state-is-exceeded-by-distinct-keys]] — the specific failure mechanism of bounded linear attention: rank-limited state causes additive interference between associations.
- [[long-range-retention-and-noise-filtering-are-conflicting-memory-requirements]] — the structural tension in bounded memory: retention and filtering pull in opposite directions.
- [[gated-delta-rule-unifies-memory-erasure-and-targeted-write-as-orthogonal-axes]] — the GDN response: two orthogonal axes of memory management that together address the tension.
- [[hybrid-linear-recurrence-and-local-attention-are-complementary-by-failure-modes]] — the architectural resolution: hybrid models route local and global context to components whose failure modes are disjoint.
- [[ssm-bounded-state-cannot-precisely-retrieve-exact-in-context-associations]] — the specific empirical failure mode at large scale: selective SSM state cannot precisely recover exact in-context key-value pairs (fuzzy memory on Phonebook).
- [[ssm-icl-gap-is-output-routing-failure-not-knowledge-gap]] — the knowledge-vs-routing dissociation: SSMs contain the same world-knowledge as Transformers but cannot route it to specific output tokens via in-context examples.
- [[hybrid-ssm-transformer-exceeds-pure-transformer-at-8b-scale]] — the empirical resolution: a sparse hybrid (7% attention layers) closes the retrieval/ICL gap and exceeds the pure Transformer on all standard benchmarks.
- [[ssm-recurrent-state-quantization-error-accumulates-across-steps]] — a structural cost of recurrent compression: quantization errors in the state propagate across all future steps, unlike the KV-cache where errors are per-token and independent.
- [[ssm-output-format-more-fragile-than-knowledge-under-state-degradation]] — cross-document connection: both ICL incapacity and quantization noise show that SSM state degradation preferentially corrupts output format before world-knowledge content.
