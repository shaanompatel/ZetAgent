---
type: zettel
concepts: [kv-cache, selectivity, state-space-model]
created: 2026-06-30
kind: connection
---

# Selective state space models answer attention's growing KV cache with a fixed-size state that never grows during generation

An attention-based decoder must retain a cache of every key and value computed so far in order to attend over the full context at each generation step, so the memory and per-step compute this cache requires keeps growing as more tokens are generated. A selective state space model carries its entire compressed context in a fixed-size hidden state instead: generating each new token updates that one state in place and discards nothing extra to store, so the memory and per-step compute needed stay constant no matter how many tokens have already been produced. This is not an incremental optimization of the same inference strategy — it is the structural opposite of what makes attention's inference cost grow with sequence length, and it is the direct mechanism behind state-space models' measured inference-throughput advantage over similarly-sized attention-based models at autoregressive generation.

## Links

- qualifies [[transformer-parallelism-applies-to-training-not-autoregressive-inference]] — that note identifies the Transformer's growing-cache autoregressive inference as the bottleneck remaining after the Transformer's own contribution; this note names a different architecture's mechanism that removes that specific bottleneck, complicating (without overturning, since it is a claim about the Transformer specifically) the implication that inference-time sequentiality is an unavoidable cost of sequence modeling generally.

## Sources

- [[mambda#^mamba-06]]
- [[mambda#^mamba-11]]
- [[mambda#^mamba-12]]
- [[mambda#^mamba-79]]
- [[mambda#^mamba-80]]
