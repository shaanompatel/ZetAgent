---
type: zettel
concepts: [state-space-model, recurrence, transformer, sequence-modeling]
created: 2026-06-22
kind: connection
---

# Both SSMs and Transformers use a different computational mode for training vs. inference

LTI structured SSMs can be computed as a global convolution (for training, where the full input sequence is available simultaneously) or as a linear recurrence (for inference, where tokens arrive one at a time). The Transformer exploits a structurally parallel asymmetry: its decoder uses causal masking during training to process all positions in parallel (equivalent to the convolution mode), while at inference it generates autoregressively one token at a time (equivalent to the recurrence mode). Both architectures exploit the same pattern — a mathematically equivalent parallel form for training parallelism, switching to a sequential form for autoregressive generation — but realize it through entirely different mechanisms. For SSMs, the duality is algebraic: the convolution kernel is derived from the recurrence parameters. For Transformers, it is achieved through masking: the attention matrix is blocked to prevent positions from attending to the future. This structural parallel is not a coincidence — it reflects a constraint common to all autoregressive sequence models: training on known targets can be parallelized, but generation is inherently sequential. The mechanisms differ; the problem is the same.

## Links

- parallels [[decoder-causal-masking-enables-parallel-training-with-autoregressive-generation]] — causal masking is the Transformer's mechanism for the same train-inference asymmetry that SSMs exploit through the recurrence-convolution duality; the shared structure is what this zettel names.
- contextualizes [[selectivity-breaks-the-global-convolution-form-of-ssms]] — the loss of the convolution form (the training-mode efficiency) under selectivity is the cost of breaking the SSM's train-inference duality mechanism; this zettel shows why that loss matters.

- supported-by [[input-only-forget-gates-enable-parallel-training-of-linear-rnns]] — input-only gate parameterization is the structural condition that makes the SSM chunkwise training-mode possible; without it, the gate values could not be precomputed in parallel, collapsing the train/inference duality.

- parallels [[shared-weight-mtp-head-enables-stable-long-speculative-drafts]] — shared-weight MTP addresses the same train/inference distribution shift at the level of multi-token prediction heads: training on ground-truth hidden states vs. inference on self-generated states is the analogous mismatch; shared weights reduce this shift by exposing the head to multiple generation horizons during training.

## Sources

- [[mambda#^mamba-11]]
- [[mambda#^mamba-12]]
- [[mambda#^mamba-24]]
