---
type: zettel
concepts: [sequence-modeling, context-compression, recurrence, attention]
created: 2026-06-22
kind: reframing
---

# Sequence modeling is context compression under a capacity constraint

Every sequence model must, at each step, derive an output from all prior context. The fundamental tradeoff is how that context is stored: attention stores the full context explicitly (the KV cache holds every past token's key and value), which is maximally informative but grows without bound; recurrent models compress the full history into a fixed-size state, which is maximally efficient but only as good as the compression. This framing unifies the apparent diversity of sequence architectures under a single axis: they are all solving the same compression problem, just at different points on the capacity-efficiency curve. An architecture with infinite state is just attention; an architecture with a 1-dimensional state is a simple averaging recurrence. The interesting design question is not "which architecture?" but "how much state, and how well can the model use it?" — where "use it well" means selectively retaining what matters and discarding what doesn't, rather than accumulating all inputs uniformly. This reframing clarifies why attention is simultaneously the most effective and least efficient sequence model: it refuses to compress at all.

## Links

- contextualizes [[attention-is-content-addressing-over-key-value-memory]] — the content-addressing framing of attention describes the retrieval mechanism; this compression framing explains why attention is expensive: it is the zero-compression limit.
- contextualizes [[self-attention-achieves-constant-sequential-depth-at-quadratic-sequence-cost]] — the O(n²) cost of attention is the cost of refusing to compress: storing every past token makes retrieval distance-invariant but memory-unbounded.
- contextualizes [[removing-recurrence-makes-order-a-learned-representation]] — removing recurrence (and its state) trades one kind of context representation for another; this framing shows that the real tradeoff is compression quality, not just order encoding.
- generalizes [[lti-ssms-cannot-selectively-ignore-irrelevant-context]] — LTI SSMs are the concrete failure case of this principle: fixed dynamics accumulate noise equally with signal, instantiating the low-quality-compression endpoint.
- generalizes [[hardware-aware-scan-recovers-efficiency-for-selective-ssms]] — the scan's avoidance of materializing the full state is an instance of bounded-capacity compression operating under memory constraints.
- generalizes [[selectivity-makes-larger-state-dimension-useful]] — the ablation result instantiates the compression framing: capacity without selectivity does not improve compression quality.
- generalizes [[ssm-state-and-kv-cache-are-the-same-memory-tradeoff]] — the KV-cache vs. SSM-state tradeoff instantiates both endpoints of this compression principle simultaneously.
- qualified-by [[selectivity-breaks-the-global-convolution-form-of-ssms]] — achieving good context compression (selectivity) comes at the cost of losing the efficient convolution form; compression quality has a real engineering price.
- contextualized-by [[rnn-gating-is-a-special-case-of-ssm-discretization]] — RNN gating is the classical compression mechanism; this zettel shows that gating is formally derivable as a special case of selective SSM discretization (N=1), grounding the compression-with-selectivity principle in a precise theoretical framework rather than an ad hoc design heuristic.
- contextualized-by [[linear-attention-state-is-a-fast-weight-matrix-updated-by-online-sgd]] — the fast-weight framing clarifies how compression happens in linear attention: the state matrix is fit to the observed key-value pairs, and what gets retained depends on the regression objective and optimizer.
- generalizes [[gated-delta-rule-unifies-memory-erasure-and-targeted-write-as-orthogonal-axes]] — the gated delta rule addresses both failure modes of bounded-state compression (noise accumulation via gating, imprecise writes via delta rule); this compression principle organizes why both are needed.
- generalizes [[linear-attention-memory-collisions-arise-when-state-is-exceeded-by-distinct-keys]] — linear attention memory collisions are the concrete failure mode when context length exceeds state capacity; this zettel is a specific instantiation of the capacity constraint.
- generalizes [[long-range-retention-and-noise-filtering-are-conflicting-memory-requirements]] — the retention/filtering tension is a direct consequence of bounded-state compression: any policy that retains more signals also retains more noise, and the compression framing names why this is structural.
- generalizes [[ssm-icl-gap-is-output-routing-failure-not-knowledge-gap]] — the ICL routing failure is a concrete cost of bounded-state compression: the recurrent state compresses context but cannot preserve specific in-context format cues for precise output routing.
- generalizes [[ssm-bounded-state-cannot-precisely-retrieve-exact-in-context-associations]] — the Phonebook fuzzy-memory result is another concrete instantiation: bounded recurrent state cannot faithfully represent all in-context associations as individually recoverable.
- generalizes [[ssm-recurrent-state-quantization-error-accumulates-across-steps]] — quantization error propagation is another cost of context compression into a single state: a corrupted compressed representation affects all future predictions simultaneously, a failure mode absent from uncompressed KV-cache architectures.
- generalizes [[latentmoe-reduces-hidden-dimension-to-multiply-experts-at-fixed-inference-cost]] — LatentMoE applies a compression principle within each MoE layer: projecting into a smaller latent space before routing enables more expert combinations at fixed inference cost, analogous to how bounded recurrent state enables efficient inference.
- generalizes [[shared-weight-mtp-head-enables-stable-long-speculative-drafts]] — shared-weight MTP compresses multi-step prediction into a single head, enabling speculative drafts at arbitrary depth; this is bounded-state prediction at the token generation level.
- generalizes [[ssm-output-format-more-fragile-than-knowledge-under-state-degradation]] — the differential fragility of output format vs. world-knowledge under state degradation is a direct consequence of bounded context compression: the state cannot preserve all signals at equal fidelity, and transient format conventions are preferentially lost.

## Sources

- [[mambda#^mamba-17]]
- [[mambda#^mamba-18]]
