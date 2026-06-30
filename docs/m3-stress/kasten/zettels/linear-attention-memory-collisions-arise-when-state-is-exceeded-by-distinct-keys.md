---
type: zettel
concepts: [attention, content-addressing, context-compression, delta-rule]
created: 2026-06-22
kind: [distilled, reframing]
---

# Linear attention memory collisions arise when the number of distinct keys exceeds the state dimension

Linear attention maintains a matrix-valued state **S** ∈ ℝ^{d_k × d_v} that accumulates key-value outer products: **S**_t = **S**_{t-1} + v_t k_t^T. This state can be read by any query q via o = **S** q. The number of orthogonal key-value pairs this matrix can store without mutual interference is bounded by min(d_k, d_v) — the rank of the state matrix. When the input sequence contains more distinct keys than this bound, new writes superimpose on old ones in the same state space, causing memory collisions: stored associations cannot be recovered distinctly because the linear readout cannot disentangle them. This is the bounded-associative-memory failure mode for linear attention: it is not that the model forgets (there is no forgetting in vanilla linear attention), but that it cannot distinguish. The failure surface is different from softmax attention, which does not have this problem because it re-reads from the full KV cache rather than a compressed state; and different from SSMs, which compress via recurrence dynamics rather than outer-product accumulation. As sequence length grows well beyond d_k, the linear attention state becomes a superposition of many key-value associations, making precise retrieval of any single one increasingly inaccurate. This is the structural motivation for the delta rule: rather than simply adding new outer products, the delta rule subtracts the old association for the current key before adding the new one, preventing additive interference for the updated key.

## Links

- exemplifies [[sequence-modeling-is-context-compression-under-a-capacity-constraint]] — linear attention's memory collision is a concrete instantiation of the capacity-constraint failure mode: the bounded-rank state cannot faithfully represent more distinct associations than its rank, demonstrating the compression cost.
- qualifies [[attention-is-content-addressing-over-key-value-memory]] — the content-addressing framing applies to linear attention too, but with a critical caveat: without softmax re-normalization over the full KV cache, the bounded state causes retrieval accuracy to degrade when the number of keys exceeds state capacity.
- supports [[gated-delta-rule-unifies-memory-erasure-and-targeted-write-as-orthogonal-axes]] — the collision problem is the structural motivation for the delta rule component of GDN: targeted subtraction of the old association before writing the new one reduces additive interference.
- parallels [[ssm-bounded-state-cannot-precisely-retrieve-exact-in-context-associations]] — both are bounded-state retrieval-precision failures: linear attention via outer-product superposition, selective SSMs via recurrent state superposition; the failure mode is analogous across two different state representations.

## Sources

- [[gdn#^gdn-03]]
- [[gdn#^gdn-04]]
- [[gdn#^gdn-28]]
- [[gdn#^gdn-45]]
- [[gdn#^gdn-46]]
