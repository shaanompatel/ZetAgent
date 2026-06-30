---
type: zettel
concepts: [selectivity, state-space-model]
created: 2026-06-30
kind: inference
---

# Making only the discretization step input-dependent is sufficient because the state matrix only acts through it

Of the state space model's parameters, the discretization step size interacts with the continuous-time state transition matrix exclusively by exponentiation (the discrete transition is the matrix exponential of the step size times the continuous matrix), so making the step size a function of the input already makes the effective, discrete-time transition input-dependent even if the underlying continuous-time matrix itself stays fixed. This is why the step size can be singled out as carrying selectivity's most essential burden: a large step size pushes the discrete transition toward forgetting the past state and attending fully to the current input (approximating a reset), while a small step size pushes it toward ignoring the current input and preserving the existing state, and both extremes are reachable by the step size alone without needing the continuous-time matrix or the output projection to vary per step too. The choice to also make the input and output projection matrices input-dependent is an additional design decision layered on top of this minimal sufficient mechanism, not a requirement for selectivity to exist at all.

## Links

- extends [[selectivity-makes-ssm-parameters-functions-of-the-input]] — narrows the general definition (multiple parameters made input-dependent) to identify which specific parameter carries the mechanism's essential effect and why.
- qualified-by [[whether-the-discretization-steps-privileged-role-is-principled-or-inherited-is-unresolved]] — questions whether singling out the step size this way is principled or a historically inherited choice, without disputing that it is mechanistically sufficient.

## Sources

- [[mambda#^mamba-60]]
