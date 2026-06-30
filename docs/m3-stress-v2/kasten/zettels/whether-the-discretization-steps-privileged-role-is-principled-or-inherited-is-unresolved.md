---
type: zettel
concepts: [selectivity, state-space-model]
created: 2026-06-30
kind: open-question
---

# Whether the discretization step's privileged role in selectivity is principled or just inherited from RNN gating is unresolved

The discretization step size is singled out as the parameter that most needs to be made input-dependent for selectivity to work, justified by its role in determining the effective discrete-time state transition and by its formal connection to classical gated-RNN updates. But the paper does not establish from first principles that this is the uniquely correct parameter to privilege, as opposed to a choice inherited from the historical precedent of gating mechanisms in RNNs, which happened to evolve around an analogous quantity. It remains open whether some other parameterization — for instance, one that distributes input-dependence differently across the state transition and step size, rather than concentrating the most essential selectivity burden on the step size — might work as well or better, or whether the step size's role reflects something deeper about state space dynamics that would hold regardless of historical path.

## Links

- qualifies [[selectivity-in-the-discretization-step-alone-suffices]] — that note establishes that step-size selectivity is mechanistically sufficient; this note questions whether privileging the step size this way is principled or a historically inherited choice, without disputing the sufficiency claim itself.

## Sources

- [[mambda#^mamba-115]]
