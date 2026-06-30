---
type: zettel
concepts: [recurrence, sequence-modeling, positional-encoding, transformer]
created: 2026-06-22
kind: synthesis
---

# Removing recurrence makes order a learned representation

Recurrent architectures encode sequence order implicitly through state: each step's hidden state is a function of the previous state, so temporal position is baked into the computation graph by the architecture's own structure. When recurrence is removed entirely — as in the Transformer — position is no longer an architectural given. The model has no inherent sense of sequence order, so order information must be injected explicitly through positional encodings added to the input representations. This converts order from a structural assumption into a representation choice: the same architectural slot that was filled automatically by recurrence is now filled by a designed encoding. The practical consequence is that positional encodings become a first-class design decision, not an afterthought, and the choice between sinusoidal and learned encodings becomes meaningful. The fact that both approaches produce nearly identical translation quality suggests the model can learn to use positional information regardless of how it is encoded — but it cannot proceed without it.

## Links

- generalizes [[sinusoidal-positional-encoding-enables-relative-position-attention]] — sinusoidal PE is a concrete instance of the general design choice this zettel names: explicit injection of order information to replace the implicit encoding recurrence provided.
- supported-by [[decoder-causal-masking-enables-parallel-training-with-autoregressive-generation]] — causal masking is the mechanism that enables the parallel training benefit central to the recurrence-removal argument.
- supported-by [[self-attention-achieves-constant-sequential-depth-at-quadratic-sequence-cost]] — the O(1) sequential depth and resulting parallelism is the primary complexity argument for removing recurrence.
- supported-by [[transformer-separates-cross-position-communication-from-local-computation]] — the communication/computation separation shows that attention can handle the relational work recurrence used to do, making recurrence removal viable.
- qualified-by [[attention-quadratic-cost-defines-a-decade-of-efficiency-research]] — the quadratic scaling cost complicates the recurrence-removal story: the parallelism gain comes with a new bottleneck at long sequence lengths.

- contextualized-by [[sequence-modeling-is-context-compression-under-a-capacity-constraint]] — removing recurrence changes the compression strategy: the Transformer refuses recurrence's finite-state compression entirely, which the compression framing shows as the zero-compression choice (attention stores all context).
- supported-by [[global-attention-in-hybrid-enables-beyond-training-length-generalization]] — in a hybrid where Mamba layers supply implicit positional information, global attention layers can be position-free (no RoPE), concretely demonstrating that positional encoding is a design choice rather than a fixed architectural requirement.

## Sources

- [[attention-is-all-you-need#^aiayn-02]]
- [[attention-is-all-you-need#^aiayn-03]]
- [[attention-is-all-you-need#^aiayn-32]]
- [[attention-is-all-you-need#^aiayn-35]]
