---
type: zettel
concepts: [state-space-model, selectivity, linear-time-invariance, recurrence]
created: 2026-06-22
kind: tension
---

# Selectivity and the global convolution form of SSMs are mutually exclusive

LTI structured SSMs have a crucial property: because their parameters (A, B, C, Δ) are constant across time, the model's response to any input sequence can be expressed as a global convolution — a fixed kernel convolved with the input. This makes training highly parallelizable (convolutions run efficiently on modern hardware), but it requires time-invariance. Making the SSM parameters functions of the input — the selectivity mechanism — destroys this equivalence: a time-varying system cannot be written as a fixed convolution because the kernel itself changes at every step. The result is that selective SSMs can only be computed as a recurrence (sequential scan), not as a convolution. This is a genuine architectural tension: the efficiency property that made LTI SSMs trainable is precisely what selectivity removes. The hardware-aware scan algorithm exists entirely to recover the lost training efficiency — not by restoring the convolution form, but by making the recurrence fast enough through careful management of the GPU memory hierarchy. This tension explains why all prior structured SSMs were LTI: selectivity is not a free upgrade.

## Links

- qualifies [[sequence-modeling-is-context-compression-under-a-capacity-constraint]] — achieving good context compression (selectivity) comes at the cost of losing the efficient convolution form; there is no compression mechanism that is both selective and trivially parallelizable.
- contextualizes [[lti-ssms-cannot-selectively-ignore-irrelevant-context]] — the reason LTI models lack selectivity is structural: adding it would require breaking the time-invariance that enables their efficient computation.
- supported-by [[hardware-aware-scan-recovers-efficiency-for-selective-ssms]] — the hardware-aware scan is the engineering solution to this tension; it shows the tension can be resolved without restoring the convolution form.
- supported-by [[selectivity-makes-larger-state-dimension-useful]] — the ablation showing that selectivity unlocks state capacity validates the claim that accepting the engineering cost of losing the convolution form was worthwhile.
- contextualized-by [[ssm-train-inference-duality-parallels-transformer-causal-masking]] — losing the convolution form means losing the SSM's parallel training mode; the train/inference duality zettel shows why this matters architecturally.

- supported-by [[input-only-forget-gates-enable-parallel-training-of-linear-rnns]] — input-only gates (no dependency on prior hidden state) are the structural condition that makes the chunkwise parallel training possible despite selectivity; this shows the tension the tension zettel names can be partially resolved by the right gate parameterization.

## Sources

- [[mambda#^mamba-13]]
- [[mambda#^mamba-24]]
- [[mambda#^mamba-25]]
