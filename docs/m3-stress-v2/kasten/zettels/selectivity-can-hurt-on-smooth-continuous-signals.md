---
type: zettel
concepts: [selectivity]
created: 2026-06-30
kind: tension
---

# On smooth, continuous-signal data, selectivity can hurt rather than help

The case for selectivity rests on the ability to filter or remember inputs based on their content, an advantage that shows up clearly on discrete, content-dense data such as text and DNA. On raw audio waveforms, an ablation reverses this expectation: a non-selective (LTI) version of the model performs as well as or better than the selective version, and the gap moves further in the LTI model's favor as the state dimension increases. Raw audio is smooth and continuous from one timestep to the next, with little local-content reason to filter or reset state at any particular sample, so the per-step content-dependent gate selectivity adds is at best wasted flexibility and at worst harmful noise relative to a fixed, smooth-by-construction dynamic. This is a genuine boundary condition, not a tuning artifact: it indicates selectivity's benefit is conditional on the input having exploitable local discrete structure, not a universal property of sequence data.

## Links

- qualifies [[selectivity-makes-ssm-parameters-functions-of-the-input]] — names a concrete data regime where selectivity's input-dependence is a liability rather than the asset the base definition implies, without overturning the general case.
- qualifies [[sequence-modeling-is-context-compression-under-an-efficiency-constraint]] — complicates the reframing's implicit assumption that better content-aware compression is always the right axis to optimize, since on smooth signals content-blind compression wins.

## Sources

- [[mambda#^mamba-110]]
- [[mambda#^mamba-111]]
