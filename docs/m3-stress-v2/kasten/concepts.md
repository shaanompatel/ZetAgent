---
type: concepts
---

# Concept vocabulary

One entry per concept, alphabetical:
`- **<canonical>** — <one-line definition>. *aliases:* <comma list>`

- **attention** — output computed as a weighted sum of values, weighted by a query-key compatibility function. *aliases:* attention mechanism, dot-product attention, scaled dot-product attention, attention function
- **decoder-masking** — restricting a decoder's self-attention so a position cannot attend to subsequent positions, preserving the autoregressive (causal) generation property. *aliases:* causal masking, masked self-attention, look-ahead masking
- **interpretability** — the degree to which a trained model's internal computation (e.g. attention weights) can be inspected and understood by a human. *aliases:* model interpretability, attention visualization
- **multi-head-attention** — running several attention functions in parallel on different learned linear projections of queries/keys/values, then combining the results. *aliases:* multi-head, attention heads, parallel attention
- **path-length** — the number of computational hops a signal must traverse to connect two positions in a sequence model. *aliases:* maximum path length, signal path length
- **positional-encoding** — a signal added to input representations to inject token-order information into an architecture with no inherent sense of sequence order. *aliases:* position encoding, positional embedding
- **recurrence** — computing a sequence representation by updating a hidden state step by step as a function of the previous state and the current input. *aliases:* recurrent computation, recurrent neural network, RNN
- **self-attention** — attention applied within a single sequence to relate its own positions to each other, used to build that sequence's representation. *aliases:* intra-attention
- **sequential-computation** — computation that must execute in step-by-step order because each step depends on the previous one's result, blocking within-example parallelism. *aliases:* sequential operations, sequential dependency
