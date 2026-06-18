---
type: concepts
---

# Concept vocabulary

One entry per concept, alphabetical:
`- **<canonical>** — <one-line definition>. *aliases:* <comma list>`

- **attention** — output computed as a weighted sum of values where weights reflect query–key compatibility. *aliases:* attention mechanism, dot-product attention, scaled dot-product attention, self-attention, intra-attention, multi-head attention
- **content-addressing** — retrieval keyed on content similarity (query–key match) rather than fixed position. *aliases:* associative retrieval, soft lookup, key-value lookup
- **encoder-decoder** — architecture that maps an input sequence to a continuous representation (encoder) then generates output auto-regressively (decoder). *aliases:* seq2seq, sequence-to-sequence
- **multi-head-attention** — attention mechanism that projects queries, keys, and values into h parallel subspaces and combines results, enabling joint attention across representation subspaces. *aliases:* multi-head, MHA
- **path-length** — maximum number of sequential operations required to relate any two positions in a network; shorter paths aid long-range dependency learning. *aliases:* maximum path length, signal path length
- **positional-encoding** — explicit representation of token position added to embeddings in architectures lacking recurrence or convolution. *aliases:* positional embedding, position encoding
- **recurrence** — computation of a sequence hidden state by updating a previous hidden state, forcing sequential processing of positions. *aliases:* recurrent computation, sequential state update
- **sequence-transduction** — task of mapping an input sequence to an output sequence, e.g. machine translation, parsing. *aliases:* sequence modeling, transduction
