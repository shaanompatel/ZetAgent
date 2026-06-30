---
type: zettel
concepts: [state-space-model, in-context-learning, context-compression, content-addressing]
created: 2026-06-22
kind: [distilled, inference]
---

# Selective SSM state compresses but cannot precisely retrieve exact in-context key-value associations

On the Phonebook task — where a model is given a list of name → phone number pairs and asked to recall a specific number — 8B-parameter Mamba and Mamba-2 models fail at phone-book lengths beyond approximately 500 tokens, even though these models are pretrained on contexts of 4096 tokens. The models do not simply produce random numbers; they exhibit "fuzzy memory" — generating numbers that share multiple digits with the correct answer in the correct position. This behavior reveals that the information is being compressed into the recurrent state but cannot be precisely recovered as a discrete, exact entry. The Mamba selectivity mechanism helps the model decide what to emphasize while reading the phone book, but the state is still a continuous superposition of all seen key-value pairs — not a discrete set of retrievable entries. Exact retrieval of a single pair requires disentangling one association from many, which a bounded-capacity continuous state cannot do with precision as the number of entries grows. This limitation persists even in the Reversed Phonebook variant (where the model knows in advance which entry to recall), meaning that neither retrospective nor prospective selective loading fully solves the retrieval precision problem. At 3.5T training tokens, this failure mode remains: the Phonebook failure for pure SSMs is not a data volume issue but a structural retrieval precision limit.

> agent inference: The "fuzzy memory" label comes directly from the paper's description. The structural interpretation — that the recurrent state is a continuous superposition of associations, not a discrete retrievable store — is my synthesis of the Phonebook result and the compression framing; the paper provides the result and the descriptive label but does not explicitly connect it to the memory-collision or superposition mechanism.

## Links

- exemplifies [[sequence-modeling-is-context-compression-under-a-capacity-constraint]] — the Phonebook result instantiates the capacity-constraint failure mode: as the number of in-context associations grows, the bounded recurrent state cannot faithfully represent all pairs as individually recoverable.
- parallels [[linear-attention-memory-collisions-arise-when-state-is-exceeded-by-distinct-keys]] — the mechanism is analogous: in linear attention, outer-product superposition prevents exact retrieval when associations exceed state rank; in SSMs, continuous recurrent state superposition prevents exact retrieval when the number of in-context entries exceeds effective distinguishability; both are bounded-state retrieval-precision failures, though the state structure differs.
- qualifies [[selectivity-makes-larger-state-dimension-useful]] — while selectivity (input-dependent parameters) is what makes state capacity useful for filtering and compression, it does not solve the exact retrieval problem: even a large selective state is a continuous superposition, not a discrete associative store, so exact key-value retrieval degrades as associations accumulate.

## Sources

- [[mamba-study#^ms-18]]
- [[mamba-study#^ms-19]]
- [[mamba-study#^ms-20]]
- [[mamba-study#^ms-21]]
- [[mamba-study#^ms-22]]
