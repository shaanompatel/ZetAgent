---
type: concepts
---

# Concept vocabulary

One entry per concept, alphabetical:

- **attention** — output as a weighted sum of values, weighted by query–key compatibility; stores full context in KV cache. *aliases:* self-attention, attention mechanism, dot-product attention, transformer attention, KV-attention
- **content-addressing** — retrieval or routing keyed on content match rather than fixed position. *aliases:* content-based reasoning, associative recall, soft lookup
- **hardware-aware-algorithm** — an algorithm designed to minimize data movement between memory hierarchy levels (HBM → SRAM) rather than minimize raw FLOPs. *aliases:* IO-aware algorithm, memory-bandwidth-aware algorithm, kernel fusion
- **inductive-bias** — prior structural assumptions built into a model architecture that favor certain data distributions. *aliases:* architectural prior, structural bias
- **linear-time-invariance** — property of a dynamical system whose parameters are constant across time steps, enabling the convolutional computation mode. *aliases:* LTI, time-invariant, time-invariance, static kernel
- **recurrent-model** — a model that processes sequences by maintaining and updating a fixed-size hidden state at each step. *aliases:* RNN, recurrence, recurrent neural network, state recurrence
- **selective-ssm** — a structured state space model whose B, C, Δ parameters are functions of the input, breaking LTI. *aliases:* S6 model, selection mechanism, input-dependent SSM, Mamba SSM
- **sequence-compression** — the lossy encoding of a sequence context into a fixed-size representation for efficient processing. *aliases:* context compression, state compression
- **state-space-model** — a sequence model defined by a continuous ODE (h'(t) = Ah + Bx, y = Ch) that is discretized for computation, implementable as recurrence or convolution. *aliases:* SSM, S4, structured SSM, S4 model, state space sequence model, SSSM
