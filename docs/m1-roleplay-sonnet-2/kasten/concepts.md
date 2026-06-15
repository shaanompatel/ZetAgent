---
type: concepts
---

# Concept vocabulary

One entry per concept, alphabetical.
Format: `- **<canonical>** — <one-line definition>. *aliases:* <comma list>`

- **attention** — output computed as a weighted sum of values, where weights measure query–key compatibility. *aliases:* attention mechanism, self-attention, intra-attention, dot-product attention, scaled dot-product attention, multi-head attention

- **autoregressive-generation** — token-by-token output generation in which each step conditions only on previously generated tokens. *aliases:* autoregressive decoding, causal generation, left-to-right generation

- **content-addressing** — retrieval keyed on content match (query–key compatibility) rather than on position. *aliases:* associative retrieval, soft lookup, key-value matching

- **encoder-decoder** — architecture that maps an input sequence to a latent representation (encoder) and generates an output sequence from it (decoder). *aliases:* seq2seq, sequence-to-sequence

- **layer-normalization** — normalization applied across the feature dimension within a single layer, stabilizing training. *aliases:* layer norm, LayerNorm

- **parallelism** — the property of a computation that allows independent operations to execute simultaneously. *aliases:* parallelization, parallel training

- **path-length** — the number of steps required to propagate information between two positions in a network; shorter paths aid long-range dependency learning. *aliases:* dependency path, signal path length, maximum path length

- **positional-encoding** — information added to token embeddings to supply sequence order, since attention is position-agnostic. *aliases:* positional embedding, position encoding, sinusoidal encoding

- **recurrence** — sequential computation in which each state depends on the previous, as in RNNs and LSTMs. *aliases:* recurrent computation, sequential state, hidden state, RNN, LSTM

- **residual-connection** — shortcut that adds a sub-layer's input to its output before normalization, enabling gradient flow in deep networks. *aliases:* skip connection, residual, ResNet connection

- **sequence-transduction** — transformation of one sequence into another, e.g. machine translation or parsing. *aliases:* sequence modeling, transduction

- **softmax-saturation** — the regime where large-magnitude dot products drive softmax output close to zero or one, producing near-zero gradients. *aliases:* softmax collapse, gradient vanishing in softmax
