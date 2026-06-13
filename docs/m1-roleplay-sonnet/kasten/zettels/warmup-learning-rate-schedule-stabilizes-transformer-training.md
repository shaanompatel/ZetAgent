---
type: zettel
concepts: [sequence-transduction]
created: 2026-06-12
kind: distilled
---

# Warmup learning rate schedule stabilizes Transformer training

The Transformer uses a non-standard learning rate schedule with the Adam optimizer: the learning rate increases linearly for the first 4,000 training steps, then decreases proportionally to the inverse square root of the step number (lrate = d_model^{-0.5} * min(step^{-0.5}, step * warmup_steps^{-1.5})). The initial warmup phase prevents the instability that arises from applying large learning rates when the model's parameters are still near random initialization — at which point gradient estimates are high-variance and large steps lead to divergence. The subsequent decay prevents overshooting once a good region is found. This schedule is coupled to d_model: larger models (larger d_model) get smaller peak learning rates. The schedule reflects a general insight about training deep networks with adaptive optimizers: early training is qualitatively different from late training and benefits from a conservative phase before the optimizer is trusted with large steps.

## Links

- (no links to existing zettels on first ingestion)

## Sources

- [[attention-is-all-you-need#^aiayn-41]]
