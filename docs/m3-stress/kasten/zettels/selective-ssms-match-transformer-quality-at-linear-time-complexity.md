---
type: zettel
concepts: [state-space-model, selectivity, sequence-modeling, transformer]
created: 2026-06-22
kind: distilled
---

# Selective SSMs achieve Transformer-quality language modeling at linear sequence-length scaling

Mamba is the first attention-free sequence model to match a strong Transformer++ baseline (incorporating modern training recipes: rotary embeddings, SwiGLU, RMSNorm, higher learning rates) on scaling laws for language modeling, across model sizes from ~125M to ~1.3B parameters. The quality advantage grows as sequence length increases (comparing 2K vs. 8K context). On zero-shot downstream evaluations, Mamba matches baselines at roughly twice its parameter count. Mamba achieves this while scaling linearly in sequence length during training (vs. Transformer's quadratic), running inference at 4–5× higher throughput (due to constant-size state eliminating KV cache growth), and handling context up to 1M tokens in genomic and audio experiments. Prior attention-free models (S4, Hyena, RWKV, RetNet, H3) had closed the gap with Transformers on some tasks, but none matched a strong Transformer recipe on language modeling — a discrete, information-dense modality requiring content-based reasoning. The validation only extends to ~1.3B parameters; whether the advantage holds at frontier scale (7B+) is an open question.

## Links

- supported-by [[selectivity-makes-larger-state-dimension-useful]] — the language modeling quality comes from the selective SSM's ability to use state capacity effectively; the ablation result is part of the evidence base for why selectivity drives quality here.
- supported-by [[lti-ssms-cannot-selectively-ignore-irrelevant-context]] — prior SSMs (H3, Hyena) underperformed on language because they lacked selectivity; this zettel is the empirical result that selectivity was the missing ingredient.
- qualifies [[attention-quadratic-cost-defines-a-decade-of-efficiency-research]] — this zettel is a partial answer to the research agenda the inference zettel named: Mamba demonstrates that linear-time sequence modeling can match attention quality on language, though at limited scale so far.

- qualified-by [[long-range-retention-and-noise-filtering-are-conflicting-memory-requirements]] — Mamba's linear-time quality claim is further qualified by the retention/filtering tension: even with selectivity, bounded-state models face the tradeoff between retaining long-range associations and filtering noise, a tradeoff softmax attention avoids by keeping the full KV cache.
- qualified-by [[ssm-icl-gap-is-output-routing-failure-not-knowledge-gap]] — at 8B scale, pure SSMs still lag on tasks requiring in-context output routing (standard MMLU, few-shot copying); the quality match is scoped to tasks that do not require this capability.
- extended-by [[hybrid-ssm-transformer-exceeds-pure-transformer-at-8b-scale]] — a hybrid with sparse attention not only matches but exceeds the pure Transformer at 8B scale, extending the original claim while changing its character from pure-SSM parity to hybrid advantage.

## Sources

- [[mambda#^mamba-08]]
- [[mambda#^mamba-42]]
- [[mambda#^mamba-43]]
- [[mambda#^mamba-49]]
