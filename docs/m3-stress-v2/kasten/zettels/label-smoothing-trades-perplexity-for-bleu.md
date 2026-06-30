---
type: zettel
concepts: []
created: 2026-06-30
kind: tension
---

# Label smoothing improves translation quality while making the model's predicted probabilities less calibrated

Label smoothing — training against softened target distributions rather than one-hot targets, so
the model is penalized for being maximally confident even when correct — measurably hurts
perplexity (a measure of how well-calibrated and confident the model's predicted probabilities
are: the model learns to be less certain). Yet, in the same training runs, it improves translation
accuracy and BLEU score. This is a real tension between two things normally expected to move
together: a model trained to be a worse probability estimator over its own output distribution
becomes a better translator by the metric that actually matters for the task. It is evidence that
the metric a model is optimized to look good on (likelihood / perplexity) and the metric the task
actually cares about (translation quality) are not the same target, and improving one can cost the
other.

## Sources

- [[attention-is-all-you-need#^aiayn-44]]
- [[attention-is-all-you-need#^aiayn-45]]
