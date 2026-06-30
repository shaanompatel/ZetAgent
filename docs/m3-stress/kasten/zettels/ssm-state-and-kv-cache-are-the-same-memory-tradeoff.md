---
type: zettel
concepts: [state-space-model, attention, context-compression, sequence-modeling]
created: 2026-06-22
kind: connection
---

# SSM recurrent state and attention KV-cache are the same memory-capacity tradeoff seen twice

Attention's KV cache and SSMs' recurrent state solve the same problem — how to retain past context for future predictions — but at opposite extremes. The KV cache stores every past token's key and value vectors, growing linearly with sequence length and unboundedly over the context window: there is no compression, and memory cost is O(n) per token generated. The SSM state is a fixed-size matrix of dimension D×N (state dimension times model dimension), set at training time and constant throughout inference regardless of how long the sequence is: there is maximal compression, and memory cost is O(1) per token generated. The SSM's state bound is what enables its constant-time inference and 4–5× throughput advantage over Transformers: without a growing KV cache, the model can use much larger batch sizes. But the bound is also the SSM's limitation: a fixed state can only retain finitely many "slots" of history, and unlike the KV cache, old information is overwritten when the state is updated. These are not different engineering choices — they are the two endpoints of the compression-capacity tradeoff: KV cache = zero compression, infinite capacity; SSM state = full compression, bounded capacity. The interesting design space is in between, which is why hybrid architectures (SSM layers interleaved with attention) exist.

## Links

- exemplifies [[sequence-modeling-is-context-compression-under-a-capacity-constraint]] — this zettel instantiates the compression framing at both extremes: KV cache (zero compression) and SSM state (full compression); the general claim organizes both.
- parallels [[self-attention-achieves-constant-sequential-depth-at-quadratic-sequence-cost]] — the O(n²) training cost and O(n) inference memory of attention, and the O(1) inference memory and bounded recall of SSMs, are both costs of the same fundamental tradeoff stated from different ends.

- qualified-by [[hybrid-linear-recurrence-and-local-attention-are-complementary-by-failure-modes]] — hybrid architectures show that the two-endpoint framing is not the full story: combining linear recurrence with local attention lets a model operate near both endpoints simultaneously for different context scopes, rather than committing to one.

- qualified-by [[hybrid-ssm-transformer-exceeds-pure-transformer-at-8b-scale]] — the hybrid demonstrates a third point on the tradeoff: using only 4/56 attention layers yields partial KV-cache growth (from 4 attention layers only) while retaining most SSM inference efficiency, occupying a favorable interior point between the two extremes.
- qualified-by [[ssm-recurrent-state-quantization-error-accumulates-across-steps]] — the two-endpoint framing describes capacity and efficiency tradeoffs, but the compressed endpoint (SSM state) also differs from the uncompressed endpoint (KV-cache) in quantization sensitivity: state errors propagate across all future steps via transition matrix products, while KV-cache errors are local to individual token retrievals.

## Sources

- [[mambda#^mamba-01]]
- [[mambda#^mamba-17]]
- [[mambda#^mamba-49]]
- [[mambda#^mamba-50]]
