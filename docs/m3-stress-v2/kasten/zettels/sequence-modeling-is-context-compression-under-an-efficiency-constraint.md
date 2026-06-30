---
type: zettel
concepts: [context-compression, selectivity]
created: 2026-06-30
kind: reframing
---

# Sequence modeling is fundamentally about compressing context into a state, and the efficiency/effectiveness tradeoff of a model is how well it does that compression

A sequence model's job, on this framing, is to compress a sequence's context into a state it can use to produce outputs; the recurring efficiency-vs-effectiveness tradeoff across sequence-model families is reducible to how well a model performs this compression. A model that stores the entire context explicitly and uncompressed (attending over everything seen so far) is maximally effective at using the context but pays for that with a state that grows with sequence length, so working with it gets more expensive the longer the sequence runs. A model that compresses context into a small, fixed-size state is cheap to run regardless of sequence length, but its effectiveness is capped by how much of the context that small state can actually retain. Good compression — keeping what matters about the context and discarding what doesn't — is what would let a model be both efficient (small, fixed state) and effective (a state that nonetheless captures everything needed); the harder a model's job of deciding what to keep, the more it depends on being able to make that decision based on the content it is compressing, not on a fixed rule applied uniformly regardless of content.

## Links

- generalizes [[fixed-size-state-vs-full-context-storage-is-the-attention-recurrence-efficiency-axis]] — the compression framing is the higher-level principle the attention/recurrence cost contrast is one concrete instance of.
- supported-by [[selectivity-is-what-lets-a-larger-state-be-worth-its-cost]] — the empirical finding that bigger state only helps when paired with content-aware filtering is direct evidence for this framing's claim that compression quality, not state size alone, is what governs effectiveness.
- qualified-by [[selectivity-can-hurt-on-smooth-continuous-signals]] — complicates the implicit assumption that better content-aware compression is always the right axis to optimize, since on smooth signals content-blind compression wins instead.
- generalizes [[selectivity-makes-ssm-parameters-functions-of-the-input]] — selectivity is the concrete mechanism by which a model decides what context to keep, the compression-quality lever this note's framing names at the general level.

## Sources

- [[mambda#^mamba-24]]
- [[mambda#^mamba-28]]
