---
type: zettel
concepts: [state-space-model, attention, in-context-learning, transformer]
created: 2026-06-22
kind: distilled
---

# A hybrid SSM-Transformer with ~8% attention layers exceeds a pure Transformer on standard benchmarks at 8B scale

An 8B-parameter Mamba-2-Hybrid model — 43% Mamba-2 layers, 7% (4 out of 56) self-attention layers, and 50% MLP layers — trained on the same 3.5T token dataset as an equivalent 8B Transformer exceeds the Transformer on all 12 standard downstream NLU tasks, with an average accuracy improvement of 2.65 points. On the MMLU five-shot benchmark specifically, the hybrid reaches 53.60 vs. 50.07 for the Transformer. The hybrid's training efficiency (29.9% MFU) is nearly identical to the Transformer's (30.7% MFU), so the quality gain is not from additional compute. At inference for long contexts, the hybrid generates tokens up to 8× faster than the Transformer because it has only 4 attention layers (vs. 32) and thus a much smaller KV cache; at short contexts, generation speed is roughly equivalent. This result establishes that the quality advantage of Transformers over pure SSMs can be fully overcome by adding a small fraction of attention layers, while the inference efficiency advantage of SSMs is largely retained because KV-cache growth scales with the number of attention layers, not the total model depth.

## Links

- extends [[selective-ssms-match-transformer-quality-at-linear-time-complexity]] — this zettel goes beyond the pure-SSM quality-match claim: a hybrid with minimal attention not only matches but exceeds a pure Transformer at 8B scale, the largest scale tested so far, extending the original result while also changing its character (hybrid vs. pure SSM).
- supports [[hybrid-linear-recurrence-and-local-attention-are-complementary-by-failure-modes]] — the hybrid quality advantage provides large-scale empirical confirmation of the failure-mode complementarity thesis: the attention layers specifically recover the in-context learning and routing capabilities the SSM layers lack.
- qualifies [[ssm-state-and-kv-cache-are-the-same-memory-tradeoff]] — the hybrid shows the two-endpoint picture is not the only option: by using attention in only 4/56 layers, the hybrid retains most of the inference efficiency advantage of SSM state while recovering the retrieval quality of attention, demonstrating that a partial-KV-cache design occupies a favorable interior point.
- contextualized-by [[hybrid-model-quality-is-set-by-layer-type-proportions-not-ordering]] — the 8B quality result rests on an ablation-derived design principle: the layer type proportions (43% Mamba-2, 7% attention, 50% MLP) were found via systematic ablation; the result cannot be fully understood without this design context.

## Sources

- [[mamba-study#^ms-04]]
- [[mamba-study#^ms-28]]
- [[mamba-study#^ms-29]]
- [[mamba-study#^ms-30]]
- [[mamba-study#^ms-31]]
