---
type: concepts
---

# Concept vocabulary

One entry per concept, alphabetical:
`- **<canonical>** — <one-line definition>. *aliases:* <comma list>`

- **attention** — output computed as a weighted sum of values, where weights are determined by query–key compatibility. *aliases:* attention mechanism, dot-product attention, scaled dot-product attention, self-attention, intra-attention

- **causal-masking** — technique that prevents positions in a sequence from attending to future positions, enforcing auto-regressive generation. *aliases:* causal mask, autoregressive masking, decoder masking

- **content-addressing** — retrieval keyed on content match (query–key similarity) rather than position or index. *aliases:* associative retrieval, soft lookup, content-addressable memory, kv-matching

- **feed-forward-network** — position-wise fully connected sub-layer in the Transformer: two linear transformations with ReLU, applied identically to each position independently. *aliases:* FFN, position-wise FFN, feed-forward sub-layer

- **multi-head-attention** — attention mechanism that applies h parallel attention heads in lower-dimensional subspaces, concatenates results, and projects; enables attending to multiple representation subspaces simultaneously. *aliases:* multi-head, MHA

- **path-length** — maximum number of sequential operations required to propagate information between two arbitrary positions in a network, used as a measure of long-range dependency learning difficulty. *aliases:* maximum path length, signal path length

- **positional-encoding** — explicit representation of token position injected into embeddings, required when architecture lacks recurrence or convolution. *aliases:* positional embeddings, position encoding, PE, sinusoidal encoding

- **recurrence** — computational pattern where each step's output depends on the previous step's hidden state, inherently sequential. *aliases:* recurrent, RNN, LSTM, GRU, sequential computation

- **sequence-modeling** — class of tasks involving learning to represent, generate, or transduce sequential data. *aliases:* sequence transduction, sequence-to-sequence, seq2seq

- **sequence-order** — the information about token position and ordering in a sequence; the problem of representing or preserving order in a model. *aliases:* token order, positional information, order representation

- **transformer-architecture** — the specific encoder-decoder architecture using stacked self-attention and position-wise FFN sub-layers with residual connections and layer normalization. *aliases:* Transformer, transformer model, transformer network
