---
type: zettel
concepts: [attention, path-length, sequence-modeling]
created: 2026-06-22
kind: distilled
---

# Self-attention connects all positions in O(1) sequential operations but costs O(n²) per layer

Self-attention connects every pair of positions in a sequence within a single layer, requiring only O(1) sequential operations — any position can directly attend to any other, regardless of distance. By contrast, a recurrent layer requires O(n) sequential operations to propagate information from position 1 to position n, since each step depends on the previous. Convolutional layers need O(n/k) layers (contiguous kernels) or O(log_k(n)) layers (dilated kernels) to span the full sequence. The price self-attention pays for constant sequential depth is quadratic complexity per layer: O(n²·d), where n is sequence length and d is representation dimension. Recurrent layers cost O(n·d²) per layer. For typical sentence-level NLP tasks where n is small (tens to hundreds of tokens) and d is large (512+), self-attention is faster and more parallelizable. For very long sequences, the O(n²) term becomes the bottleneck. The Transformer paper notes this and suggests restricting attention to a local neighborhood of size r as a future direction.

## Links

- supports [[removing-recurrence-makes-order-a-learned-representation]] — the O(1) sequential depth and associated parallelism is a primary motivation for removing recurrence; this zettel provides the complexity argument behind that design choice.
- extended-by [[attention-quadratic-cost-defines-a-decade-of-efficiency-research]] — the quadratic cost fact in this zettel is the premise the inference zettel draws its broader conclusion from.
- qualifies [[attention-is-content-addressing-over-key-value-memory]] — the O(n²) per-layer cost is a real constraint on where content-addressing via attention can be applied; the mechanism is elegant but not free.
- contextualized-by [[decoder-causal-masking-enables-parallel-training-with-autoregressive-generation]] — causal masking is the mechanism that makes the O(1) sequential-depth claim hold during decoder training while preserving autoregressive generation at inference.
- contextualized-by [[transformer-training-cost-advantage-enables-broader-research-access]] — the O(1) sequential depth and training parallelism is the architectural basis for the training cost advantage this inference zettel notes.

- contextualized-by [[sequence-modeling-is-context-compression-under-a-capacity-constraint]] — the compression framing shows why attention's O(n²) cost is structural: it pays for the zero-compression limit of the tradeoff.
- parallels [[lti-ssms-cannot-selectively-ignore-irrelevant-context]] — attention and LTI SSMs have mirror-image problems: attention stores everything (no compression) and pays O(n²); LTI SSMs compress but cannot filter, so longer context adds noise; both are bounded by the compression-capacity tradeoff from opposite ends.
- parallels [[ssm-state-and-kv-cache-are-the-same-memory-tradeoff]] — the shared structure is the compression-capacity tradeoff: the O(n²) training cost and O(n) inference memory of attention (zero compression) directly correspond to the O(1) inference memory and bounded recall of SSM state (full compression), two faces of the same fundamental tradeoff.
- contextualizes [[hybrid-linear-recurrence-and-local-attention-are-complementary-by-failure-modes]] — the quadratic cost of full attention is the reason SWA in hybrid architectures is restricted to local windows; this zettel's complexity facts explain the scope constraint that gives hybrids their shape. — the O(n²) training cost and O(n) KV-cache inference memory of attention correspond to the O(1) inference memory and bounded recall of SSM state; this zettel's cost facts are the attention side of the tradeoff the connection zettel names.

- qualified-by [[global-attention-in-hybrid-enables-beyond-training-length-generalization]] — a small number of global attention layers in a hybrid provides position-invariant retrieval at long contexts while incurring the quadratic cost over only those few layers; this shows the O(1) depth benefit can be obtained at a fraction of the O(n²) per-layer cost when attention is used sparsely.

## Sources

- [[attention-is-all-you-need#^aiayn-38]]
- [[attention-is-all-you-need#^aiayn-39]]
- [[attention-is-all-you-need#^aiayn-40]]
- [[attention-is-all-you-need#^aiayn-42]]
