---
type: zettel
concepts: [state-space-model, linear-time-invariance, selectivity, context-compression, sequence-modeling]
created: 2026-06-22
kind: [inference, distilled]
---

# LTI SSMs cannot selectively ignore irrelevant context, so longer context hurts them

Linear time-invariant (LTI) structured state space models have parameters (A, B, C, Δ) that are fixed regardless of input content. This means the model must apply the same recurrent dynamics to every token — it cannot choose to emphasize token X and suppress token Y based on what they contain. From the convolutional perspective (which LTI models exploit for training efficiency), the convolution kernel has fixed positions and cannot adapt to variable spacing between relevant and irrelevant tokens. The empirical consequence is stark: on genomic sequences (where relevant signal is sparse across very long contexts), LTI models like HyenaDNA show degrading pretraining performance as sequence length increases beyond a point, because the increasing irrelevant context overwhelms the fixed-capacity state. This is not a failure of model size or architecture depth — it is a structural inability: a model that cannot filter cannot benefit from more context, and must instead average over more noise. The inference from this is that LTI is not merely an efficiency shortcut but a capability ceiling.

> agent inference: The claim that longer context *hurts* LTI models is drawn from the DNA scaling experiments (context-length ablation, Figure 5 Right). The structural explanation (fixed dynamics cannot filter) is grounded in the paper's §3.1 compression framing but goes beyond what is literally stated; the paper shows the result and provides the explanation as a design principle, which I am elevating here as a structural ceiling claim.

## Links

- exemplifies [[sequence-modeling-is-context-compression-under-a-capacity-constraint]] — LTI models are the concrete failure case of the compression framing: fixed dynamics accumulate noise equally with signal, making the compression low-quality.
- parallels [[self-attention-achieves-constant-sequential-depth-at-quadratic-sequence-cost]] — attention and LTI SSMs have mirror-image problems at the same scale: attention uses all context but pays O(n²); LTI SSMs compress cheaply but cannot filter, so more context just adds noise; both are bounded by the same compression-capacity tradeoff from opposite ends.
- contextualized-by [[selectivity-breaks-the-global-convolution-form-of-ssms]] — the reason LTI models lack selectivity is structural: adding it requires breaking the time-invariance that enables efficient computation.
- extended-by [[rnn-gating-is-a-special-case-of-ssm-discretization]] — the gating mechanism is the specific mechanism by which selective SSMs overcome this limitation; Δ is the gate parameter, and this zettel shows it is theoretically grounded.
- supports [[selective-ssms-match-transformer-quality-at-linear-time-complexity]] — prior LTI SSMs underperformed on language because they lacked selectivity; this zettel grounds the claim that selectivity was the missing ingredient for Transformer-quality performance.

- parallels [[long-range-retention-and-noise-filtering-are-conflicting-memory-requirements]] — the LTI failure (content-blind dynamics cannot filter noise) and the retention/filtering tension (gating causes retention loss, no-gating causes noise accumulation) are two faces of the same problem: bounded memory without content-dependent erasure cannot serve diverse memory needs.

## Sources

- [[mambda#^mamba-13]]
- [[mambda#^mamba-20]]
- [[mambda#^mamba-45]]
- [[mambda#^mamba-46]]
