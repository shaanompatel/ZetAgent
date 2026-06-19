---
type: zettel
concepts: [linear-time-invariance, state-space-model, sequence-compression]
created: 2026-06-18
kind: reframing
---

# LTI constraint prevents content-based context selection

The linear time-invariance (LTI) property — parameters constant across time steps — is what enables the efficient convolutional computation mode in structured state space models (SSMs), but it is also the source of their failure on content-sensitive tasks. An LTI model applies the same transformation at every position regardless of what token it is reading: it can track *position* (where in the sequence) but cannot track *content* (what the token is). This makes it adequate for tasks with regular, position-predictable structure (standard copying, fixed-interval dependencies) but inadequate for tasks requiring selective attention to input value — remembering a colored token while ignoring white ones, or predicting a bigram continuation only when the first element of the bigram reappears. The SSM failure on discrete information-dense data such as text is not a scale or architecture accident; it is a principled consequence of time-invariance, which means it is precisely fixable by removing that constraint rather than by scaling the architecture.

## Links

- supported-by [[ssm-selection-resolves-variable-spacing-context-filtering-and-boundary-reset]] — the three resolved failure modes are the positive demonstration of the LTI failure analysis; each resolution maps to a specific LTI incapacity.
- supported-by [[selectivity-makes-larger-state-dimension-useful]] — the state-dimension ablation makes the LTI constraint concrete at the parameter level: non-selective parameters make N irrelevant, directly demonstrating how LTI wastes capacity.
- supported-by [[architecture-gating-and-sequence-gating-are-distinct-mechanisms]] — the empirical dissociation of architecture gating from sequence gating confirms that LTI failure cannot be patched by non-sequence changes.
- qualified-by [[ssm-continuous-data-inductive-bias-is-double-edged]] — the LTI failure on discrete data is compounded by the ODE inductive bias; the two problems are related but separable.
- contextualized-by [[ssm-dual-computation-modes-trade-training-parallelism-for-inference-efficiency]] — the dual-mode property explains why LTI is valuable to preserve, contextualizing why its loss (for selectivity) is a real engineering cost.

## Sources

- [[mambda#^mam-04]]
- [[mambda#^mam-18]]
- [[mambda#^mam-19]]
- [[mambda#^mam-25]]
