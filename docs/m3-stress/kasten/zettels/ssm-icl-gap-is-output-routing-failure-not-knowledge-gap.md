---
type: zettel
concepts: [state-space-model, attention, in-context-learning, sequence-modeling]
created: 2026-06-22
kind: [inference, reframing]
---

# The SSM in-context learning gap reflects output-routing failure, not absent world-knowledge

When pure SSM models (8B Mamba and Mamba-2) are evaluated on MMLU in the standard formulation — where a model sees a question and four labeled choices (A/B/C/D), then must predict the correct letter — they lag Transformers by up to 17 points at 1.1T training tokens. But when the same task is reformulated as cloze evaluation — the model scores each answer's full text rather than routing to a single letter token — SSMs match or exceed Transformer performance at the same training budget. The knowledge is present; the failure is in routing that knowledge into a specific output token given in-context examples. The hypothesis supported by this dissociation is that self-attention is specifically effective at using in-context examples to learn output format conventions: seeing five examples of "A" answers trains the model, within context, to produce "A" next. The SSM recurrent state cannot as efficiently bind the in-context format to the output routing, because binding requires attending back to specific earlier positions and letting those positions direct the current output token — a content-addressed copy operation. The gap also partially closes with more training tokens (from 17 points at 1.1T to ~1.4 points at 3.5T), suggesting it is a data-efficiency difference in learning output routing rather than a structural architectural ceiling.

> agent inference: The routing-vs-knowledge distinction is drawn from the cloze comparison (Table 4 in the study) combined with the MMLU token-scaling result (Figure 6 and Table 3). The specific mechanism (attention-based in-context format learning) is the paper's stated hypothesis, which I am elevating as an inference. The structural reason (attention can copy from specific positions; SSM state compresses) is my extrapolation, supported by the broader evidence in the kasten.

## Links

- qualifies [[selective-ssms-match-transformer-quality-at-linear-time-complexity]] — the quality match claim must be scoped: on tasks requiring output routing from in-context examples (standard MMLU, few-shot copying), pure SSMs lag significantly at matched training budgets; the gap is smaller on knowledge retrieval in free-form format.
- exemplifies [[sequence-modeling-is-context-compression-under-a-capacity-constraint]] — the routing failure is a concrete cost of bounded-state compression: the SSM state cannot simultaneously compress the full context and precisely expose a specific format cue from in-context examples to direct a single output token.
- supports [[attention-is-content-addressing-over-key-value-memory]] — the ability to route to a specific output token from in-context examples is a concrete case of content-addressed retrieval; the SSM's failure at this supports the claim that this capability is specific to the attention mechanism.
- supported-by [[ssm-recurrent-state-quantization-error-accumulates-across-steps]] — quantization-induced verbosity (output format degradation with accuracy preservation) provides a structurally analogous failure under a different cause, confirming that output routing/format is more fragile than knowledge in SSM recurrent states.
- extended-by [[ssm-output-format-more-fragile-than-knowledge-under-state-degradation]] — this zettel identified the routing failure pattern in the ICL case; the connection zettel generalizes it across two distinct causes of state degradation (ICL capacity limits and quantization noise).

## Sources

- [[mamba-study#^ms-11]]
- [[mamba-study#^ms-12]]
- [[mamba-study#^ms-14]]
- [[mamba-study#^ms-15]]
- [[mamba-study#^ms-16]]
