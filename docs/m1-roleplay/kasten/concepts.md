---
type: concepts
---

# Concept vocabulary

One entry per concept, alphabetical. Format:
`- **<canonical>** — <one-line definition>. *aliases:* <comma list>`

- **attention** — computing an output as a sum of values weighted by query–key compatibility. *aliases:* attention mechanism, dot-product attention, scaled dot-product attention
- **computational-complexity** — asymptotic compute/memory cost of a layer or operation. *aliases:* complexity, flops, quadratic cost
- **content-addressing** — retrieval keyed on content match rather than position. *aliases:* associative retrieval, soft lookup, key-value lookup, soft key-value lookup
- **distance-invariance** — cost/path between two elements being independent of their positional distance. *aliases:* position-independence
- **inductive-bias** — structural assumptions an architecture builds in about its data. *aliases:* architectural prior
- **long-range-dependencies** — dependencies between distant sequence positions. *aliases:* distant dependencies, long-term dependencies
- **multi-head-attention** — running several attention functions in parallel over projected subspaces. *aliases:* attention heads, single-head attention
- **parallelization** — how far computation avoids sequential ordering across positions. *aliases:* sequential computation, parallelism, sequential operations
- **path-length** — number of network steps a signal traverses between two positions. *aliases:* signal path, maximum path length
- **positional-encoding** — explicit injection of token-order information into representations. *aliases:* position embedding, positional embedding, sinusoidal encoding
- **recurrence** — computing each step's state from the previous step's state. *aliases:* rnn, recurrent, hidden state
- **self-attention** — attention relating positions within a single sequence. *aliases:* intra-attention
- **training-stability** — keeping optimization well-conditioned (gradients neither vanishing nor exploding). *aliases:* gradient saturation, vanishing gradients
- **transformer** — the attention-only encoder–decoder architecture of Vaswani et al. 2017. *aliases:* (none yet)
