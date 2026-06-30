---
type: zettel
concepts: [recurrence, selectivity, delta-rule, context-compression]
created: 2026-06-22
kind: synthesis
---

# The gated delta rule unifies global memory erasure and targeted precision write as two orthogonal axes

Managing a bounded recurrent memory requires two distinct operations: clearing old irrelevant content to prevent accumulation of noise (memory erasure) and precisely updating specific key-value associations without disturbing others (targeted write). Prior linear RNN architectures each addressed only one of these. Mamba2's gated update rule **S**_t = α_t **S**_{t-1} + v_t k_t^T uses a scalar decay α_t ∈ (0,1) to uniformly shrink all key-value associations at every step, enabling rapid memory clearance but without discrimination — it forgets fast and slow information equally. DeltaNet's delta rule **S**_t = **S**_{t-1}(I - β_t k_t k_t^T) + β_t v_t k_t^T surgically replaces the old association for key k_t with a new value, preserving everything else — precise but without a global erasure mechanism for irrelevant content. The gated delta rule **S**_t = **S**_{t-1}(α_t(I - β_t k_t k_t^T)) + β_t v_t k_t^T nests the scalar decay inside the Householder transition, making erasure and precision write independently parameterized. Setting α_t → 0 collapses to pure erasure (forget everything); setting α_t → 1 collapses to the pure delta rule (only correct the specific association). These two axes correspond to two different failure modes in bounded memory: interference from accumulated old content (addressed by gating) and imprecision in storing new content (addressed by the delta rule).

## Links

- extends [[rnn-gating-is-a-special-case-of-ssm-discretization]] — this zettel continues the line from the Mamba gating synthesis: where that zettel showed gating is principled (SSM discretization with N=1), this zettel shows how gating combines with the delta rule to address a distinct memory management dimension that gating alone cannot handle.
- exemplifies [[sequence-modeling-is-context-compression-under-a-capacity-constraint]] — the gated delta rule addresses both failure modes of bounded-state compression: accumulation of noise (via α_t decay) and imprecision of targeted writes (via delta rule); it is a concrete design for how to use bounded state capacity well.
- supported-by [[linear-attention-memory-collisions-arise-when-state-is-exceeded-by-distinct-keys]] — the collision problem is the structural motivation for the gated delta rule: memory collisions (additive interference when distinct keys exceed state rank) show why targeted writes (the delta rule component) are needed alongside global erasure (the gating component).
- supported-by [[long-range-retention-and-noise-filtering-are-conflicting-memory-requirements]] — the S-NIAH dissociation (DeltaNet fails on noise filtering, Mamba2 fails on long-range retention) provides the empirical evidence that the two axes are genuinely distinct requirements; GDN addresses both and outperforms each standalone.
- extends [[linear-attention-state-is-a-fast-weight-matrix-updated-by-online-sgd]] — the gated delta rule is the concrete instantiation of the fast-weight update principle: gating adds weight decay (α_t), the delta rule adds a regression-loss correction step; together they implement SGD with weight decay on the regression objective, refining the abstract online-learner mechanism this zettel names.
- exemplifies [[recurrent-transition-matrices-form-an-expressiveness-hierarchy]] — the gated delta rule (scalar α_t decay + rank-1 Householder write) is a specific position in the expressiveness hierarchy: it combines two levels (scalar decay and low-rank transition) rather than using either alone. — the gated delta rule is the concrete instantiation of the fast-weight update principle: gating = weight decay, delta rule = proper regression-loss gradient step; together they are SGD with weight decay on the regression objective, making the abstract fast-weight framing precise and actionable.

- qualified-by [[attention-quadratic-cost-defines-a-decade-of-efficiency-research]] — GDN is another data point in the research agenda the quadratic-cost inference named: it demonstrates that linear-time recurrent architectures can recover both associative precision (delta rule) and memory management (gating) that prior linear models lacked, making the linear-time case stronger.

## Sources

- [[gdn#^gdn-09]]
- [[gdn#^gdn-10]]
- [[gdn#^gdn-20]]
- [[gdn#^gdn-23]]
- [[gdn#^gdn-24]]
