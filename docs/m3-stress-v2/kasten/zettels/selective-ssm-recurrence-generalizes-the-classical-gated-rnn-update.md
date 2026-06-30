---
type: zettel
concepts: [selectivity, recurrence]
created: 2026-06-30
kind: inference
---

# The selective state space model recurrence generalizes the classical gated-RNN update as a special case

Under a specific, restricted choice of parameters and dimensions, the general selective state-space recurrence reduces exactly, algebraically, to the textbook gated-RNN update: a learned gate computed from the current input decides what fraction of the new input enters the state and what fraction of the previous state is kept, combining them as a weighted average. This is more than a loose analogy — it is a formal derivation, holding the general mechanism's parameters fixed to particular values rather than an independently-invented similar idea. Reading it the other direction: the selective state-space recurrence is a generalization of gated RNNs, one that additionally allows a much larger, expandable state dimension (gated RNNs are normally restricted to a state of dimension one in this correspondence) and a parameterization grounded in continuous-time state-space theory rather than chosen heuristically. The historical RNN gating mechanism is therefore not an alternative to selectivity but an instance of it, discovered independently and earlier without the connection to discretization that motivates the more general form.

## Links

- generalizes [[gated-rnn-update]] — the selective recurrence is the higher-level mechanism this specific, dimension-1 update instantiates.

## Sources

- [[mambda#^mamba-50]]
- [[mambda#^mamba-51]]
- [[mambda#^mamba-104]]
