---
type: zettel
concepts: [recurrence, selectivity]
created: 2026-06-30
kind: distilled
---

# A gated RNN update is a special, dimension-restricted case of the selective state-space recurrence

The classical gated-RNN update — a state of dimension one, updated at each step as a weighted average of its previous value and the current input, with the weight itself computed from the current input by a learned gate — is what the general selective state-space recurrence reduces to under one specific, narrow parameter choice (a single-dimensional state, a particular fixed transition value, and the gate computed from the input through a linear projection and a softplus-derived nonlinearity). The reduction is exact and derivable algebraically from the selective recurrence's general discretization formulas, not an approximate resemblance. Outside that narrow parameter choice, the general mechanism allows a much larger state dimension and a continuous-time-theory-grounded parameterization that the classical gated-RNN formulation does not have access to.

## Links

- exemplifies [[selective-ssm-recurrence-generalizes-the-classical-gated-rnn-update]] — this is the concrete, dimension-1 special case the general selective recurrence reduces to.

## Sources

- [[mambda#^mamba-51]]
- [[mambda#^mamba-104]]
