---
type: concepts
---

# Concept vocabulary

One entry per concept, alphabetical:
`- **<canonical>** — <one-line definition>. *aliases:* <comma list>`

- **attention** — a mechanism that computes an output as a weighted sum of values, with weights determined by the compatibility between a query and a set of keys. *aliases:* attention mechanism, self-attention, cross-attention, scaled dot-product attention, dot-product attention, intra-attention, linear attention, linear Transformer, kernelized attention
- **content-addressing** — retrieval keyed on content match (query–key similarity) rather than fixed position. *aliases:* associative retrieval, soft lookup, key-value memory
- **context-compression** — compressing a sequence context into a bounded-capacity state while retaining the information needed for downstream prediction. *aliases:* context summarization, state compression, context-to-state compression
- **delta-rule** — a weight update rule that selectively erases the old association for a given key before writing the new key-value pair, reducing interference between stored associations; implements a targeted memory write in contrast to additive outer-product accumulation. *aliases:* delta update rule, Widrow-Hoff rule, DeltaNet update
- **encoder-decoder** — an architecture pattern in which one module (encoder) maps an input sequence to a representation and another (decoder) generates an output sequence from that representation. *aliases:* seq2seq, sequence-to-sequence, encoder decoder
- **in-context-learning** — the ability of a language model to perform tasks by learning from examples provided in its input context at inference time, without updating model weights. *aliases:* ICL, few-shot learning, in-context examples, in-context prompting
- **linear-time-invariance** — the property of a dynamical system whose parameters do not change as a function of time or input, making it equivalent to a linear recurrence or global convolution. *aliases:* LTI, time-invariant, time-invariance, LTI SSM
- **multi-head-attention** — an extension of attention that runs h independent attention functions in parallel on projected subspaces and concatenates the results. *aliases:* multi-head, multihead attention
- **path-length** — the number of operations (in a network) a signal must traverse between two positions; shorter paths ease learning long-range dependencies. *aliases:* maximum path length, signal path, dependency path
- **positional-encoding** — information injected into token representations to supply sequence-order information that is absent from the attention operation itself. *aliases:* positional embedding, position encoding, position embedding
- **recurrence** — a computation pattern in which each step's output depends on the previous step's hidden state, enforcing sequential processing. *aliases:* recurrent, RNN, LSTM, GRU, sequential computation
- **selectivity** — the ability of a sequence model to filter or retain inputs in an input-dependent (content-aware) way along the sequence dimension, as opposed to applying fixed dynamics to all positions equally. *aliases:* selective, input-dependent selection, content-based selection, selective SSM
- **sequence-modeling** — the task of modeling or transforming sequences of discrete or continuous elements, including language modeling, translation, and transduction. *aliases:* sequence transduction, sequence-to-sequence learning, language modeling
- **state-space-model** — a class of sequence models defined by a latent state evolving under parameterized dynamics (A, B, C, Δ), capable of computation as either a linear recurrence or a global convolution. *aliases:* SSM, structured SSM, S4, S6, state space model, selective state space model, Mamba
- **transformer** — a sequence transduction architecture based entirely on attention mechanisms, dispensing with recurrence and convolution. *aliases:* Transformer, transformer architecture, transformer model
