---
type: zettel
concepts: [selective-ssm, attention, recurrent-model]
created: 2026-06-18
kind: inference
---

# Content-based recurrence extrapolates to unseen lengths where positional attention fails

On the induction heads task — trained at sequence length 256, evaluated at lengths up to 1,048,576 — Mamba (with selective SSM) solves the task perfectly at all test lengths, while all attention variants (including those with positional encodings designed for length generalization such as xPos) degrade to near-random beyond roughly twice the training length. The likely mechanism: attention models learn the task by attending to specific positions relative to the current token, and their positional encoding schemes do not generalize to positions they have never seen. Mamba's selective recurrence, by contrast, learns the task as an algorithm over state dynamics — write the relevant token to state when seen, reset when not needed, read back on the appropriate trigger — without any positional indexing. By extension, content-based recurrent algorithms may have a systematic advantage over position-indexed attention for tasks requiring length generalization, because the algorithm specification is position-free. This is an inference from the experimental results; the mechanistic explanation (what computational structure Mamba actually learns for induction heads) is not characterized in the paper.

## Links

- qualifies [[sequence-modeling-is-context-compression-under-a-capacity-constraint]] — the extrapolation result shows the recurrent compression is not just efficient but qualitatively more robust to length shift than the lossless attention alternative on algorithmic tasks, complicating the pure efficiency framing.
- qualified-by [[whether-selective-ssms-support-transformer-ecosystem-affordances-is-open]] — the induction-head extrapolation is encouraging evidence for ICL generalization, but it is a narrow proxy; broader ICL capability at scale remains untested.

## Sources

- [[mambda#^mam-53]]
- [[mambda#^mam-54]]
- [[mambda#^mam-55]]
