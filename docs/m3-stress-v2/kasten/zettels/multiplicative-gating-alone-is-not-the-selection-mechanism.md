---
type: zettel
concepts: [selectivity]
created: 2026-06-30
kind: distilled
---

# Multiplicative gating alone is not the same thing as the selection mechanism

"Gating" in its popular, loose sense usually means a learned multiplicative interaction somewhere in a network — an elementwise product between a signal and a sigmoid- or similarly-bounded function of the input. The selection mechanism is a narrower, more specific claim: that the state space model's core recurrence parameters themselves (the discretization step and the input/output projection matrices) are made functions of the input, changing the model's effective dynamics at every timestep rather than just modulating a signal after the fact. A model can contain gating in the loose sense without having selectivity in this specific sense, and the difference is not merely terminological: on synthetic tasks built to require content-aware filtering (such as Selective Copying), architectures with ordinary multiplicative gating but without input-dependent recurrence dynamics fail, while the selective recurrence formulation succeeds. Selectivity is a special, mechanistically precise case of gating, not a synonym for it.

## Links

- qualifies [[selectivity-makes-ssm-parameters-functions-of-the-input]] — sharpens the definition by ruling out a plausible but weaker reading (ordinary multiplicative gating) that the base definition could otherwise be confused with.

## Sources

- [[mambda#^mamba-66]]
- [[mambda#^mamba-92]]
- [[mambda#^mamba-93]]
- [[mambda#^mamba-95]]
