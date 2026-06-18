---
type: zettel
concepts: [recurrence, positional-encoding, sequence-order]
created: 2026-06-18
kind: synthesis
---

# Removing recurrence makes sequence order an explicit design choice

In recurrent models, sequence order is a structural given: the hidden state h_t is computed as a function of h_{t-1} and the current input, so order is baked into the computational graph — the model cannot attend to position 5 before position 4 because position 4 does not yet exist as a computed state. Dropping recurrence eliminates this inductive bias entirely. The Transformer, lacking recurrence or convolution, has no inherent notion of order; it must represent position explicitly via positional encodings added to the input embeddings. This converts order from an architectural constraint into a representation choice — sinusoidal functions, learned embeddings, and other schemes become interchangeable plug-ins. The Transformer's ablation confirms that sinusoidal and learned encodings produce nearly identical results on WMT 2014 English-German, suggesting neither encoding type is clearly dominant for the tasks tested.

The deeper implication is architectural: the Transformer is position-agnostic by default and position-aware by injection, whereas recurrent models are position-aware by default and distance-agnostic by training. This is not merely a different implementation of the same thing — it opens the design space (relative position encodings, rotary embeddings, etc.) while removing a prior that may sometimes be useful.

## Links

- contextualizes [[self-attention-connects-all-positions-in-constant-hops]] — the O(1) path-length gain is possible precisely because position order is no longer enforced by the graph; without explicit positional encoding the model would be fully permutation-invariant.
- contextualized-by [[causal-masking-decouples-parallel-training-from-sequential-inference]] — causal masking is the concrete mechanism by which the decoder enforces order without recurrence; it shows how positional order is re-injected into a permutation-agnostic architecture.
- qualified-by [[sinusoidal-positional-encoding-extrapolation-claim-is-untested]] — one claimed advantage of explicit positional encoding (sinusoidal extrapolation to longer sequences) is unverified in this paper.
- supported-by [[transformer-generalizes-across-task-types-without-architectural-change]] — the task-agnosticism is partly a consequence of not having recurrence's sequential-locality bias baked in.

## Sources

- [[attention-is-all-you-need#^aiayn-07]]
- [[attention-is-all-you-need#^aiayn-11]]
- [[attention-is-all-you-need#^aiayn-12]]
- [[attention-is-all-you-need#^aiayn-41]]
- [[attention-is-all-you-need#^aiayn-44]]
- [[attention-is-all-you-need#^aiayn-47]]
- [[attention-is-all-you-need#^aiayn-69]]
