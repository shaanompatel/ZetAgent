---
type: zettel
concepts: [selective-ssm, linear-time-invariance, sequence-compression]
created: 2026-06-18
kind: synthesis
---

# SSM selection resolves variable spacing, context filtering, and boundary reset

The selective state space mechanism — making Δ, B, C functions of the input — addresses three distinct failure modes of LTI models under one mechanism. First, **variable spacing**: selective models can filter out irrelevant noise tokens between relevant ones (setting Δ→0 to treat them as transient), solving tasks like selective copying where token positions are not predictable from the task description alone. Second, **context filtering**: because the model can selectively reset its state at any time, it does not accumulate irrelevant history; its performance can therefore improve monotonically with context length, whereas LTI models plateau or degrade because they cannot ignore old noise. Third, **boundary resetting**: when multiple independent sequences are concatenated in a batch, an LTI model bleeds information across the boundary; a selective model can learn to reset (Δ→∞ effectively clears the state) at sequence boundaries, handling packed-batch training correctly. All three capabilities derive from the same mechanism: the ability to modulate state transition speed and selectivity based on what token is currently being read, rather than applying a fixed dynamic at every step.

## Links

- supports [[lti-constraint-prevents-content-based-context-selection]] — provides the positive account of what selection achieves, grounding the LTI-failure analysis in concrete failure mode categories.
- generalizes [[ssm-selection-mechanism-generalizes-rnn-forget-gate]] — the three failure-mode resolutions are the abstract functional description; the Δ gate mechanism is the specific instance that achieves them.
- supported-by [[selective-ssm-makes-b-c-delta-functions-of-the-input]] — the concrete parameterization (B,C,Δ as input projections) is the mechanism that enables the three resolution capabilities.
- supported-by [[architecture-gating-and-sequence-gating-are-distinct-mechanisms]] — the architectural gating vs. sequence gating distinction confirms that only sequence-axis selectivity achieves these resolutions.

## Sources

- [[mambda#^mam-43]]
- [[mambda#^mam-44]]
- [[mambda#^mam-25]]
