---
type: zettel
concepts: [context-compression, kv-cache, recurrence]
created: 2026-06-30
kind: connection
---

# Attention's quadratic cost and recurrent models' limited effectiveness are the same context-compression tradeoff seen from opposite sides

Attention-based models do not compress context at all: a decoder must explicitly retain every previously seen key and value (a cache that grows with sequence length) to attend over them, which is exactly what makes per-step inference cost grow and training cost scale quadratically with sequence length — the model is effective because it keeps everything, but that is also the entire source of its expense. Recurrent models sit at the opposite end of the same axis: they compress context into a fixed-size hidden state from the start, which keeps their per-step cost constant regardless of how long the sequence has run, but caps their effectiveness at whatever that fixed-size state manages to retain — recurrence's classic difficulty modeling long-range dependencies is a symptom of compressing too aggressively, not a separate problem. These are not two unrelated architecture properties; they are the same underlying state-size-vs-information-retained tradeoff, with attention sitting at the "no compression, maximal cost" extreme and plain recurrence at the "maximal compression, capped effectiveness" extreme.

## Links

- exemplifies [[sequence-modeling-is-context-compression-under-an-efficiency-constraint]] — this attention-vs-recurrence contrast is the concrete two-endpoint case of the general compression-tradeoff principle.
- parallels [[self-attention-trades-quadratic-cost-for-constant-path-length]] — both notes describe attention's same quadratic-cost-for-effectiveness tradeoff, but from different causal accounts: that note treats the cost as following from connecting every position pair, this note treats it as following from storing the context uncompressed; the two accounts are compatible structural readings of the same fact.
- qualifies [[recurrence-makes-sequence-order-an-architectural-given]] — that note frames recurrence's tradeoff purely around sequential order/parallelism; this note adds that recurrence's fixed-size state is also why its long-range effectiveness is capped, a cost beyond the parallelism one.

## Sources

- [[mambda#^mamba-24]]
- [[mambda#^mamba-25]]
