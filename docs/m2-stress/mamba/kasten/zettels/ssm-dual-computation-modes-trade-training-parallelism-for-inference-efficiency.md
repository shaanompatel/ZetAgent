---
type: zettel
concepts: [state-space-model, recurrent-model, linear-time-invariance]
created: 2026-06-18
kind: distilled
---

# SSM dual computation modes trade training parallelism for inference efficiency

A structured state space model (SSM) with linear time-invariant (LTI) parameters can be computed in two equivalent ways. In **recurrent mode**, the hidden state h_t is updated step by step (h_t = Āh_{t-1} + B̄x_t, y_t = Ch_t), requiring O(L) sequential steps but only constant memory — suitable for autoregressive inference where inputs arrive one at a time. In **convolutional mode**, the same computation is expressed as a convolution of the input sequence with a fixed kernel K derived from (C, Ā, B̄), enabling fully parallel training over the whole sequence at once. The two modes produce identical outputs; the convolutional mode is only available when (Ā, B̄) are time-invariant (i.e., the kernel K does not change). This duality is what made prior LTI SSMs computationally attractive: they could train fast (parallel convolution) and infer fast (constant-state recurrence). Breaking LTI — as Mamba's selection mechanism does — eliminates the convolutional shortcut and requires a new efficient computation strategy.

## Links

- contextualizes [[lti-constraint-prevents-content-based-context-selection]] — the dual-mode duality is exactly what makes LTI valuable to preserve: breaking LTI (for selectivity) sacrifices the convolutional training mode, making the engineering cost of selection clear.
- qualified-by [[selective-ssm-makes-b-c-delta-functions-of-the-input]] — the dual mode holds only under LTI; the selection mechanism that makes B,C,Δ input-dependent eliminates the convolutional mode, restricting the SSM to recurrent-only computation.

## Sources

- [[mambda#^mam-16]]
- [[mambda#^mam-17]]
- [[mambda#^mam-18]]
- [[mambda#^mam-28]]
