---
type: concepts
---

# Concept vocabulary

One entry per concept, alphabetical:
`- **<canonical>** — <one-line definition>. *aliases:* <comma list>`

- **attention** — output computed as a weighted sum of values, weighted by a query-key compatibility function. *aliases:* attention mechanism, dot-product attention, scaled dot-product attention, attention function
- **context-compression** — the framing of sequence modeling as compressing a sequence's context into a state, with the efficiency/effectiveness tradeoff of a sequence model characterized by how well it compresses that context. *aliases:* compressing context, state compression, context-into-state compression
- **decoder-masking** — restricting a decoder's self-attention so a position cannot attend to subsequent positions, preserving the autoregressive (causal) generation property. *aliases:* causal masking, masked self-attention, look-ahead masking
- **hardware-aware-algorithm** — an algorithm explicitly designed around a hardware accelerator's memory hierarchy (e.g. minimizing IO between slow and fast GPU memory) rather than only minimizing FLOPs. *aliases:* IO-aware algorithm, kernel fusion, memory-hierarchy-aware computation
- **interpretability** — the degree to which a trained model's internal computation (e.g. attention weights) can be inspected and understood by a human. *aliases:* model interpretability, attention visualization
- **kv-cache** — the growing store of past keys and values an attention-based decoder must retain and re-read at every generation step to attend over prior context. *aliases:* key-value cache, KV cache, attention cache
- **linear-time-invariance** — the property of a sequence model whose dynamics (parameters governing how state updates) are fixed and identical across all timesteps, equivalent to being computable as either a linear recurrence or a convolution. *aliases:* LTI, time-invariant dynamics, time-invariant model
- **multi-head-attention** — running several attention functions in parallel on different learned linear projections of queries/keys/values, then combining the results. *aliases:* multi-head, attention heads, parallel attention
- **path-length** — the number of computational hops a signal must traverse to connect two positions in a sequence model. *aliases:* maximum path length, signal path length
- **positional-encoding** — a signal added to input representations to inject token-order information into an architecture with no inherent sense of sequence order. *aliases:* position encoding, positional embedding
- **recurrence** — computing a sequence representation by updating a hidden state step by step as a function of the previous state and the current input. *aliases:* recurrent computation, recurrent neural network, RNN
- **selectivity** — the context-aware, input-dependent ability of a sequence model to focus on or filter out particular inputs as they enter or leave its sequential state, by making the model's parameters functions of the input. *aliases:* selection mechanism, selective state space model, S6, input-dependent parameterization
- **self-attention** — attention applied within a single sequence to relate its own positions to each other, used to build that sequence's representation. *aliases:* intra-attention
- **sequential-computation** — computation that must execute in step-by-step order because each step depends on the previous one's result, blocking within-example parallelism. *aliases:* sequential operations, sequential dependency
- **state-space-model** — a sequence model that maps an input sequence to an output through an evolving latent state, computable as either a linear recurrence or, when its dynamics are time-invariant, a convolution. *aliases:* SSM, structured state space model, S4, state space sequence model
