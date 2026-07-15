---
type: zettel
concepts: [learning-rate, training, optimization]
created: 2026-07-08
kind: distilled
---

# Transformer uses a learning rate schedule that increases linearly during warmup then decreases by inverse square root of steps

The training schedule for the Transformer increases the learning rate linearly for the first 4000 steps (warmup_steps), then decreases it proportionally to the inverse square root of the total step number. The formula is: lrate = d_model^(-0.5) × min(step_num^(-0.5), step_num × warmup_steps^(-1.5)). This two-phase schedule allows early training stability during warmup (when the model's parameters are most volatile) while avoiding local minima later through continued learning rate decay.

## Links

- supports [[transformer-achieves-state-of-art-translation-with-lower-training-cost]] — the two-phase learning rate schedule enables stable and efficient training, contributing to the achieved quality.

## Sources

- [[attention-is-all-you-need#^aiayn-56]]
- [[attention-is-all-you-need#^aiayn-57]]
