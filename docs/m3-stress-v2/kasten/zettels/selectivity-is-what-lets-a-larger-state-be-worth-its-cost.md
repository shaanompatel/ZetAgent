---
type: zettel
concepts: [selectivity, state-space-model, context-compression]
created: 2026-06-30
kind: inference
---

# A larger state dimension only pays off when the input and output projections are also selective

Increasing a state space model's state dimension gives it more room to compress context into, which should in principle let it retain more information. An ablation isolating this effect finds that increasing the state dimension produces a meaningful improvement only in the configuration where the input and output projection matrices are also selective (input-dependent); when those projections are held non-selective, enlarging the state dimension yields little to no improvement, and is even mildly harmful in the audio domain. This indicates that state capacity alone is not the limiting factor — a bigger state is only useful if the model can also be selective about what it writes into and reads out of that larger space, since otherwise the extra capacity has no content-aware way to be put to use and simply becomes more compressed, undifferentiated history rather than more usable context.

## Links

- supports [[sequence-modeling-is-context-compression-under-an-efficiency-constraint]] — shows directly that state capacity (compression budget) is only valuable in combination with selective control over what fills it, reinforcing the reframing's claim that compression quality, not raw capacity, is the operative axis.

## Sources

- [[mambda#^mamba-84]]
- [[mambda#^mamba-85]]
