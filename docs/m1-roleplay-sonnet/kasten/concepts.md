---
type: concepts
---

# Concept vocabulary

One entry per concept, alphabetical:
`- **<canonical>** — <one-line definition>. *aliases:* <comma list>`

- **attention** — output as a weighted sum of values, where weights are determined by query-key compatibility. *aliases:* attention mechanism, dot-product attention, scaled dot-product attention, self-attention, intra-attention

- **autoregressive** — generation where each output token depends on all previously generated tokens. *aliases:* causal decoding, auto-regressive

- **content-addressing** — retrieval keyed on content match rather than position index. *aliases:* associative retrieval, soft lookup, content-based addressing

- **encoder-decoder** — neural architecture that first encodes an input sequence to a latent representation, then decodes it to an output sequence. *aliases:* seq2seq, sequence-to-sequence

- **layer-normalization** — normalization applied across the feature dimension of each token's representation. *aliases:* layer norm, LayerNorm

- **multi-head-attention** — running multiple attention functions in parallel on learned projections then concatenating. *aliases:* multi-head, MHA

- **parallelism** — ability to execute computations simultaneously rather than sequentially. *aliases:* parallelization, parallel computation

- **path-length** — minimum number of sequential operations separating two positions in a sequence model, governing long-range dependency learning. *aliases:* maximum path length, signal path length

- **positional-encoding** — representation of token position injected into embeddings when the model lacks inherent position sensitivity. *aliases:* positional embedding, position encoding, PE

- **recurrence** — sequential computation where each step depends on the previous step's hidden state. *aliases:* recurrent computation, RNN, LSTM, GRU

- **residual-connection** — adding a layer's input directly to its output to ease gradient flow through deep networks. *aliases:* skip connection, residual

- **sequence-transduction** — mapping one sequence to another, as in machine translation or parsing. *aliases:* sequence modeling, sequence-to-sequence transduction

- **softmax-saturation** — condition where softmax inputs are so large in magnitude that gradients become vanishingly small. *aliases:* softmax gradient vanishing, saturation

- **weight-sharing** — using the same parameter matrix in multiple roles within a model. *aliases:* parameter sharing, tied weights, weight tying
