---
type: zettel
concepts: [selective-ssm, attention, recurrent-model]
created: 2026-06-18
kind: open-question
---

# Whether selective SSMs support Transformer ecosystem affordances is open

Transformer-based language models have accumulated a rich ecosystem of techniques built on their specific architectural properties: supervised fine-tuning, RLHF, instruction tuning, in-context learning, quantization, sparse prompting, and prompt-based adaptation. Whether selective SSMs like Mamba support these affordances comparably is an important open question with significant deployment implications. Some affordances may transfer directly (fine-tuning on downstream tasks), others may require non-obvious adaptation (RLHF depends on a well-behaved reward landscape that may differ for recurrent models), and others may not transfer at all (in-context learning in Transformers is hypothesized to arise from attention-based induction head circuits — Mamba achieves the induction task via a recurrent mechanism, but whether its ICL generalizes to harder multi-step reasoning or few-shot generalization at scale has not been tested at the sizes where Transformer ICL is most impressive, i.e., 7B+ parameters). The paper explicitly flags this as a limitation and a direction for future work.

## Links

- qualifies [[content-based-recurrence-extrapolates-to-unseen-lengths-where-positional-attention-fails]] — the induction-head extrapolation result is encouraging for ICL, but induction heads are a narrow proxy; broader ICL capability remains untested.

## Sources

- [[mambda#^mam-79]]
- [[mambda#^mam-80]]
- [[mambda#^mam-55]]
