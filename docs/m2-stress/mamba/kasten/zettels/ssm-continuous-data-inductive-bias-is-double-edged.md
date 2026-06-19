---
type: zettel
concepts: [state-space-model, inductive-bias, selective-ssm]
created: 2026-06-18
kind: tension
---

# SSM continuous-data inductive bias is double-edged

Structured state space models are discretizations of continuous-time ODE systems, giving them a strong inductive bias toward continuous-signal data (audio waveforms, video, physiological signals). For perceptual modalities, this bias is an advantage: the model's prior matches the data's smoothness and temporal structure, and LTI models can already dominate on these tasks. For discrete, information-dense modalities (text, DNA sequences), the same bias becomes a liability: the model wants to treat inputs as samples from a smooth underlying signal, but they are not — a token at position t has no principled smooth relationship to the token at position t+1. Selectivity (Mamba's mechanism) patches this by allowing the model to treat some inputs as noise to filter and others as signal to retain, partially overcoming the continuous bias. But this is a correction layered on a structurally mismatched inductive prior, not a removal of the bias. The paper's ablation finding that complex-valued states help on audio but hurt on text is one symptom: the optimal model architecture may genuinely differ by modality, and a universal selective SSM is a compromise rather than a perfect solution.

## Links

- qualifies [[lti-constraint-prevents-content-based-context-selection]] — the LTI failure on discrete data is not only about time-invariance; it is also about a mismatch between the ODE-derived inductive bias and the discrete, non-smooth structure of language and genomics.

## Sources

- [[mambda#^mam-48]]
- [[mambda#^mam-49]]
- [[mambda#^mam-78]]
