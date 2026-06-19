---
type: zettel
concepts: [selective-ssm, recurrent-model, state-space-model]
created: 2026-06-18
kind: distilled
---

# SSM selection mechanism generalizes RNN forget gate

The selective SSM's Δ parameter is a principled generalization of the heuristic gating mechanism used in RNNs (LSTMs, GRUs). Formally (Theorem 1 of Gu and Dao 2024): when the state dimension N=1, A=−1, B=1, and Δ is parameterized as sΔ=Linear(x) with τΔ=softplus, the selective SSM recurrence reduces exactly to g_t = σ(Linear(x_t)), h_t = (1−g_t)h_{t-1} + g_t·x_t — the standard gated RNN update, where g_t is a learned gate controlling how much of the previous state to retain versus how much to write from the current input. The difference is that the SSM derives this gating from the principled discretization of continuous-time ODE systems (specifically, the zero-order hold discretization), rather than imposing it as an ad hoc architecture choice. In Mamba's full form (N=16, all D channels), Δ broadcasts a scalar gate across all state dimensions — a low-rank gating that generalizes the N=1 case while keeping parameter count small.

## Links

- exemplifies [[ssm-selection-resolves-variable-spacing-context-filtering-and-boundary-reset]] — the Δ gate is the concrete mechanism by which variable spacing and context filtering are achieved; Theorem 1 shows why.
- supports [[selective-ssm-makes-b-c-delta-functions-of-the-input]] — Theorem 1 provides the principled grounding for why Δ (specifically) is parameterized the way it is; the gating connection justifies the softplus + broadcast parameterization choice.
- extended-by [[ssm-b-and-c-parameters-implement-content-addressed-state-write-and-read]] — B and C add content-addressed write and read selectivity beyond what Δ alone provides; this extends the gating theorem's coverage to the full input–state and state–output pathways.

## Sources

- [[mambda#^mam-41]]
- [[mambda#^mam-42]]
- [[mambda#^mam-44]]
