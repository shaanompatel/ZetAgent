---
type: zettel
concepts: [attention, content-addressing, recurrence, sequence-modeling]
created: 2026-06-22
kind: reframing
---

# The linear attention recurrent state is a fast weight matrix updated by online gradient descent

Linear attention — the family of architectures that replaces softmax with a kernel and reformulates the computation as a linear recurrence — has a state matrix **S** that evolves at each token. The online learning perspective (Liu et al., 2024) reveals what this state actually is: a weight matrix that is being continuously trained, at inference time, to minimize a local regression objective. Specifically, the recurrence **S**_t = **S**_{t-1} + v_t k_t^T implements one step of gradient descent on the loss ½‖**S** k_t - v_t‖² with learning rate 1: write the new key-value association by taking one gradient step toward remembering (k_t → v_t). Reading from the state (**o**_t = **S**_t q_t) is then retrieval from the current weight matrix — a query into an associative store that has been fit to the observed key-value pairs. This perspective unifies the apparently diverse zoo of linear RNN architectures: they differ in what regression objective they minimize and what optimizer (learning rate, weight decay) they apply. Linear attention uses the inner-product loss without weight decay; Mamba2 adds scalar weight decay (α_t); DeltaNet uses the proper ‖**S** k_t - v_t‖² regression loss without weight decay; Gated DeltaNet uses the regression loss with adaptive weight decay. The taxonomy of architectures becomes a taxonomy of online learners — a more analytically transparent classification than treating each as an ad hoc recurrence.

> agent inference: The "state as fast weight matrix" reframing is drawn from the online learning framework formalized by Liu et al. (2024) and applied here to unify the architecture family; the specific taxonomy in terms of loss and optimizer is Table 1 of the GDN paper.

## Links

- exemplifies [[attention-is-content-addressing-over-key-value-memory]] — the fast-weight interpretation makes the content-addressing analogy exact for linear attention: the state S is a weight matrix fit to map keys to values, and output is a linear read from that fit; the GDN paper's online learning framework makes this correspondence formal rather than metaphorical.
- contextualizes [[sequence-modeling-is-context-compression-under-a-capacity-constraint]] — the fast-weight framing clarifies *how* compression happens in linear attention: the state is a weight matrix with bounded capacity (dimension d_k × d_v), so what gets compressed is determined by the regression objective and optimizer the model uses.
- extended-by [[gated-delta-rule-unifies-memory-erasure-and-targeted-write-as-orthogonal-axes]] — the gated delta rule is the concrete instantiation of this fast-weight update with both weight decay and regression-loss correction; this zettel names the general principle.

## Sources

- [[gdn#^gdn-21]]
- [[gdn#^gdn-22]]
- [[gdn#^gdn-23]]
- [[gdn#^gdn-49]]
- [[gdn#^gdn-50]]
