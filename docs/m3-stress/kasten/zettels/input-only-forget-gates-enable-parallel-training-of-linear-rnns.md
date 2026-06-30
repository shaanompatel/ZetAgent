---
type: zettel
concepts: [recurrence, selectivity, sequence-modeling]
created: 2026-06-22
kind: synthesis
---

# Modern linear RNN forget gates depend only on the current input, not prior state, enabling parallel training

Classical RNN gating (LSTM forget gates) computes the gate value as a function of both the current input x_t and the previous hidden state h_{t-1}: g_t = σ(W_h h_{t-1} + W_x x_t + b). This sequential dependency means the gate value at step t cannot be computed until the state at step t-1 is known, forcing the entire recurrence to proceed one step at a time. Modern linear RNN architectures (GLA, Mamba2, DeltaNet, Gated DeltaNet) remove the dependency on the prior hidden state from the gate: the decay parameter α_t or writing strength β_t is computed as a function of only the current input token. With gate values that are functions of inputs only, all gate values can be computed in parallel from the input sequence before the recurrence begins — transforming the gating from a sequential bottleneck into a preprocessing step. The recurrence itself must still be applied sequentially (or via parallel scan), but it is now a simpler linear recurrence with data-dependent coefficients rather than a nonlinear recurrence with state-dependent gates. This architectural choice — input-only gates — is the primary reason modern linear RNNs can use the same chunkwise parallel training strategies as linear Transformers, even though they have state. It parallels the move from full softmax attention (which cannot be chunked) to linear attention (which can), and from LSTM (non-parallelizable) to selective SSMs (parallelizable via scan).

## Links

- extends [[rnn-gating-is-a-special-case-of-ssm-discretization]] — this zettel extends the gating synthesis by identifying the specific architectural constraint (input-only, not state-dependent) that transforms principled gating from a parallelism barrier into a parallelism-compatible mechanism.
- supports [[selectivity-breaks-the-global-convolution-form-of-ssms]] — state-dependent gates (classical RNN) would be an even worse case of breaking the convolution form; the input-only restriction is what preserves enough structure to enable the chunkwise parallel training algorithm.
- parallels [[decoder-causal-masking-enables-parallel-training-with-autoregressive-generation]] — causal masking is the Transformer's mechanism for achieving parallel training despite causal dependency; input-only gates are the linear RNN's mechanism for achieving parallel training despite recurrent state; both convert sequential-seeming computation into a parallel-first form by a structural constraint.

- supports [[ssm-train-inference-duality-parallels-transformer-causal-masking]] — input-only gates are the structural condition that makes the SSM training-mode (chunkwise parallel) possible: because gate values at each step are functions of input only, they can be precomputed before the recurrence begins, enabling the parallel-training mode the duality zettel names.

## Sources

- [[gdn#^gdn-14]]
- [[gdn#^gdn-30]]
- [[gdn#^gdn-47]]
- [[gdn#^gdn-48]]
