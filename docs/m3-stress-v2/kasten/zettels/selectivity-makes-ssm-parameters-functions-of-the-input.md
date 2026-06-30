---
type: zettel
concepts: [selectivity, linear-time-invariance, state-space-model]
created: 2026-06-30
kind: distilled
---

# Selectivity makes a state space model's parameters functions of the input, breaking time-invariance and the convolutional computation mode

A structured state space model (SSM) maps an input sequence to an output through an evolving latent state, governed by parameters that determine how the state updates at each step. Prior SSMs hold these parameters constant across every timestep — a property called linear time-invariance (LTI) — which lets the same model be computed either as a recurrence or, equivalently, as a single convolution applied across the whole sequence. Selectivity changes this by making several of those parameters (specifically the ones controlling how much of the current input enters the state, how much prior state is forgotten, and how the state is read out to produce output) functions of the current input itself, rather than fixed values shared across all timesteps and all inputs. This input-dependence is what lets the model decide, token by token, whether to let a given input affect its state at all — but it also breaks the equivalence to convolution, since a convolution kernel is fixed and cannot vary its behavior per input; a selective SSM can only be computed recurrently, one step at a time, by construction.

## Links

- qualified-by [[hardware-aware-scan-recovers-the-efficiency-selectivity-breaks]] — selectivity's loss of the cheap convolutional computation mode is exactly the cost that note's hardware-aware algorithm exists to pay back.
- exemplifies [[sequence-modeling-is-context-compression-under-an-efficiency-constraint]] — selectivity is the concrete mechanism by which a model decides what context to keep, the compression-quality lever the general framing names.
- qualified-by [[multiplicative-gating-alone-is-not-the-selection-mechanism]] — sharpens this definition by ruling out a weaker, plausible-but-wrong reading (ordinary multiplicative gating without input-dependent recurrence dynamics).
- qualified-by [[selectivity-can-hurt-on-smooth-continuous-signals]] — identifies a data regime (smooth continuous signals) where the input-dependence this note defines is a liability rather than the asset it is elsewhere.
- extended-by [[selectivity-in-the-discretization-step-alone-suffices]] — narrows this general definition to identify which specific parameter carries the mechanism's essential effect.

## Sources

- [[mambda#^mamba-02]]
- [[mambda#^mamba-18]]
- [[mambda#^mamba-30]]
- [[mambda#^mamba-31]]
