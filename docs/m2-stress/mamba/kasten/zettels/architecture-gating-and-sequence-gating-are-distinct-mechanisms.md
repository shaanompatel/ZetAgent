---
type: zettel
concepts: [selective-ssm, linear-time-invariance, recurrent-model]
created: 2026-06-18
kind: synthesis
---

# Architecture gating and sequence gating are distinct mechanisms

Two distinct notions of "gating" in sequence models are often conflated, but they have different computational effects. **Architecture gating** (multiplicative interactions in the MLP or projection sense) applies pointwise at each position — it is a function of the current token's representation, not of the token's relationship to the rest of the sequence. A SwiGLU activation or a gated linear unit is architecture gating: it modulates what a given vector becomes, but it does not interact along the sequence axis. **Sequence gating** (or selection) modulates how information propagates along the sequence — it controls whether a token at position t affects the state that will be visible at position t+k. Only sequence gating (realized by Δ in the selective SSM) is needed to solve content-based tasks like Selective Copying; architecture gating alone cannot change the spacing behavior of what enters and exits the recurrent state. This distinction is empirically validated: H3 and Hyena (architectures with multiplicative gating but LTI inner SSMs) only partially solve Selective Copying, while the S6 (selective) inner layer solves it regardless of the outer architecture (Table 1 of Gu and Dao 2024).

## Links

- supports [[lti-constraint-prevents-content-based-context-selection]] — clarifies that the problem is not resolvable by non-sequence architectural changes, which tightens the LTI analysis.
- supports [[ssm-selection-resolves-variable-spacing-context-filtering-and-boundary-reset]] — the three failure-mode resolutions all require sequence-axis gating specifically.

## Sources

- [[mambda#^mam-25]]
- [[mambda#^mam-26]]
- [[mambda#^mam-52]]
- [[mambda#^mam-83]]
- [[mambda#^mam-84]]
