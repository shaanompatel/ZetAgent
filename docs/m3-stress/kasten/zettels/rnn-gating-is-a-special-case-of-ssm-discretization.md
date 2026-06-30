---
type: zettel
concepts: [state-space-model, selectivity, recurrence, sequence-modeling]
created: 2026-06-22
kind: synthesis
---

# RNN gating is a special case of selective SSM discretization

The gating mechanisms of RNNs — the forget gate in LSTMs, the update gate in GRUs — were originally introduced as practical heuristics to control how much past state a recurrent network carries forward. Mamba's Theorem 1 shows this is not merely analogous but formally derivable: when the selective SSM is specialized to state dimension N=1, A=-1, B=1, and Δ parameterized as a linear projection of the input with softplus nonlinearity, the selective SSM recurrence takes exactly the form g_t = σ(Linear(x_t)), h_t = (1-g_t)·h_{t-1} + g_t·x_t — the standard gated RNN update. The Δ parameter, which controls the balance between persisting state and attending to the current input, is the principled generalization of the RNN gate: large Δ focuses on the current input (gate open), small Δ persists the existing state (gate closed). What was a heuristic design decision in early RNN literature is thus a consequence of discretizing a continuous linear system; the principled foundation provides better theoretical grounding, cleaner parameterizations (via discretization rules), and a natural way to scale: increasing state dimension N and adding input-dependent B, C parameters generalizes gating in ways that heuristic architectures did not systematically explore.

## Links

- extends [[lti-ssms-cannot-selectively-ignore-irrelevant-context]] — the gating mechanism is the specific mechanism by which selective SSMs overcome the LTI limitation; Δ is the gate parameter that allows selective filtering, and this zettel shows it is theoretically grounded, not a patch.
- contextualizes [[sequence-modeling-is-context-compression-under-a-capacity-constraint]] — RNN gating is the classical compression mechanism; this zettel shows it is a special case of the more general selective SSM framework, placing both under the same compression-with-selectivity principle.

- extended-by [[gated-delta-rule-unifies-memory-erasure-and-targeted-write-as-orthogonal-axes]] — the gated delta rule extends the gating analysis by showing how gating (here: the α_t decay factor) combines with the orthogonal delta-rule mechanism to address two distinct memory management requirements.
- extended-by [[recurrent-transition-matrices-form-an-expressiveness-hierarchy]] — the RNN gating result (N=1 scalar/diagonal case) is the simplest end of the transition-matrix expressiveness hierarchy; this zettel situates that result in a broader taxonomy from scalar to low-rank to full-rank.
- extended-by [[input-only-forget-gates-enable-parallel-training-of-linear-rnns]] — this zettel extends the gating synthesis by identifying the specific constraint (input-only, no prior-state dependency) that converts principled gating from a parallelism barrier into a parallelism-compatible mechanism.

## Sources

- [[mambda#^mamba-34]]
- [[mambda#^mamba-35]]
- [[mambda#^mamba-36]]
- [[mambda#^mamba-37]]
