---
type: zettel
concepts: [selectivity, state-space-model]
created: 2026-06-30
kind: distilled
---

# Selective state space models extrapolate thousands of times beyond their training length on tasks where attention variants fail near it

On the synthetic induction-heads task, a selective state space model trained on short sequences continues to solve the task correctly at sequence lengths roughly 4000 times longer than what it was trained on, scaling correctly up to sequences on the order of a million tokens. Attention-based variants, including ones specifically designed to improve length extrapolation (such as rotary-style or xPos-style relative position schemes), instead degrade sharply once evaluated much beyond roughly twice their training length on the same task. The contrast suggests the selective recurrence's content-aware, fixed-size state mechanism generalizes a learned solution across sequence length far more robustly than attention's position-relative mechanisms do, at least for tasks whose solution does not depend on sequence length itself.

## Links

- qualifies [[sinusoidal-positional-encoding-lets-relative-position-be-a-linear-function]] — that note records the untested claim that sinusoidal encoding may allow length extrapolation; this note supplies a direct empirical test on a comparable task where attention-based relative-position schemes, including extrapolation-targeted ones, instead fail well short of large extrapolation factors.

## Sources

- [[mambda#^mamba-68]]
- [[mambda#^mamba-69]]
