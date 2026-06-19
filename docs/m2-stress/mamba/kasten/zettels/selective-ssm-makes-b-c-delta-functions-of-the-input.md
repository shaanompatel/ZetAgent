---
type: zettel
concepts: [selective-ssm, state-space-model, linear-time-invariance]
created: 2026-06-18
kind: distilled
---

# Selective SSM makes B, C, Δ functions of the input

In a selective state space model (S6 / Mamba's inner layer), the parameters B, C, and Δ are computed as learned projections of the current input x rather than being fixed constants. Concretely: B = Linear_N(x), C = Linear_N(x), and Δ = softplus(Broadcast_D(Linear_1(x))), where Linear_d denotes a parameterized projection to dimension d. This makes these parameters time-varying (different at each sequence position), converting the model from linear time-invariant (LTI) to time-varying. The state transition matrix A remains fixed. The consequence is that the model can now modulate how information propagates along the sequence based on the content of the current token — a token can be selectively written into or read from the hidden state depending on its value. This breaks the convolutional computation mode (which requires fixed parameters) and requires an alternative efficient algorithm.

## Links

- supports [[ssm-selection-resolves-variable-spacing-context-filtering-and-boundary-reset]] — the concrete parameterization (B=Linear_N(x), C=Linear_N(x), Δ=softplus·Linear_1(x)) is the mechanism that enables variable-spacing, context-filtering, and boundary-reset capabilities.
- supported-by [[ssm-selection-mechanism-generalizes-rnn-forget-gate]] — Theorem 1 provides principled grounding for Δ's parameterization; the gating connection justifies the softplus + broadcast choice.
- qualifies [[ssm-dual-computation-modes-trade-training-parallelism-for-inference-efficiency]] — making B,C,Δ input-dependent removes the LTI property, which eliminates the convolutional computation mode that makes SSMs training-efficient.

## Sources

- [[mambda#^mam-27]]
- [[mambda#^mam-28]]
- [[mambda#^mam-05]]
