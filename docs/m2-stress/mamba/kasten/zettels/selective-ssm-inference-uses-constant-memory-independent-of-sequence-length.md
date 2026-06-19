---
type: zettel
concepts: [selective-ssm, recurrent-model, attention, sequence-compression]
created: 2026-06-18
kind: distilled
---

# Selective SSM inference uses constant memory independent of sequence length

At autoregressive inference time, a Transformer must maintain a key-value (KV) cache of all previous tokens — a memory store that grows linearly with sequence length and is the bottleneck for both memory consumption and inference throughput at long contexts. A selective SSM (Mamba) in recurrent mode maintains only a fixed hidden state of size D×N per layer (D: model dimension, N: state dimension), regardless of how many tokens have been processed. This gives Mamba constant memory cost at inference, enabling much larger batch sizes than a Transformer at the same parameter count. Empirically, Mamba achieves 4–5× higher inference throughput than comparable Transformer models, and the advantage grows with sequence length because the KV cache's memory pressure grows while the SSM's stays flat. The tradeoff is that the SSM's fixed state is a compressed summary — any information lost to the compression cannot be recovered by re-reading the context, unlike a Transformer that can always attend back to any previous token.

## Links

- exemplifies [[sequence-modeling-is-context-compression-under-a-capacity-constraint]] — the constant-memory property is the concrete manifestation of the recurrent compression tradeoff: the state is always D×N regardless of context length, so compression is total.
- supports [[selectivity-makes-larger-state-dimension-useful]] — the efficiency advantage at inference depends on N being small; the ablation showing N=16 suffices with selectivity explains why this is practically viable.
- parallels [[memory-bandwidth-bottleneck-motivates-hardware-aware-scan-and-flash-attention]] — both concerns stem from the same design principle: avoid materializing large intermediate tensors (KV cache / expanded SSM state); keep only compact final outputs in HBM.

## Sources

- [[mambda#^mam-70]]
- [[mambda#^mam-71]]
- [[mambda#^mam-09]]
