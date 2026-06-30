---
type: zettel
concepts: [state-space-model, recurrence, sequence-modeling]
created: 2026-06-22
kind: [inference, reframing]
---

# Quantization error in an SSM recurrent state amplifies across decoding steps, unlike in the attention KV-cache

In a recurrent sequence model such as Mamba, the hidden state at step t is updated by h_t = A_t h_{t-1} + B_t x_t, where A_t is the state transition matrix. If quantization introduces an additive error e_t at step t, unrolling the recursion shows that this error propagates into all future steps: the error at later step T contains the term (∏_{j=t+1}^{T} A_j) e_t — the original quantization error amplified by the product of all subsequent transition matrices. Errors from earlier steps therefore compound with every new token generated, potentially growing unbounded over a long context or long generation. In practice, the Mamba SSM state cache in NVFP4-quantized deployment (Nemotron 3 Super) shows up to 40% increase in verbosity when the SSM state cache is stored in FP16 rather than FP32, even when model weights and activations remain in BF16/FP8. This contrasts structurally with the attention KV-cache: each stored key and value is an independent representation of a past token, so a quantization error in one entry corrupts only retrieval from that one past position and does not propagate to contaminate other entries or future steps. The SSM state is a compressed superposition of the entire context history, so any corruption in it affects all future predictions simultaneously. The fix used in practice — stochastic rounding before casting to FP16 — addresses systematic bias accumulation specifically (RTNE introduces zero-variance, non-zero-mean rounding bias that grows coherently over steps, while stochastic rounding is unbiased in expectation, converting systematic drift to random noise).

> agent inference: The comparison to attention KV-cache independence is my synthesis connecting the Nemotron quantization finding (§4.3) to the structural difference between compressed recurrent state and uncompressed key-value pairs. The Nemotron report derives the error amplification formula but does not explicitly compare to the KV-cache independence case.

## Links

- qualifies [[ssm-state-and-kv-cache-are-the-same-memory-tradeoff]] — the memory-tradeoff zettel frames SSM state and KV-cache as endpoints of the same compression axis; this zettel qualifies that framing by showing the two endpoints differ radically in their sensitivity to quantization noise: the compressed endpoint (SSM state) amplifies errors, while the uncompressed endpoint (KV-cache) does not.
- exemplifies [[sequence-modeling-is-context-compression-under-a-capacity-constraint]] — the error amplification is a consequence of context compression: by encoding all past context into a single bounded state, any corruption in that state propagates to all future steps that depend on it; the KV-cache avoids this by refusing to compress.
- supports [[ssm-icl-gap-is-output-routing-failure-not-knowledge-gap]] — the verbosity increase under SSM state quantization (output format degradation without accuracy collapse) provides a structurally similar dissociation: recurrent state corruption preferentially corrupts the output routing/termination signal before corrupting world-knowledge content, consistent with the ICL routing failure finding.
- qualifies [[hardware-aware-scan-recovers-efficiency-for-selective-ssms]] — the hardware-aware scan solves the training-time bandwidth bottleneck for SSMs; this zettel shows that an inference-time bandwidth optimization (quantizing the SSM cache to FP16) creates a different problem — error accumulation — that the scan's training design does not address, because training with chunked State Space Duality does not materialize the autoregressive cache behavior.
- supports [[ssm-output-format-more-fragile-than-knowledge-under-state-degradation]] — the quantization verbosity finding (output format degradation with accuracy preservation) provides the mechanistic basis for the connection zettel: error accumulation in the recurrent state preferentially corrupts the output format signal before world-knowledge, because format signals are more transient and step-dependent.

## Sources

- [[nemotron#^nem-59]]
- [[nemotron#^nem-60]]
- [[nemotron#^nem-61]]
- [[nemotron#^nem-62]]
- [[nemotron#^nem-64]]
- [[nemotron#^nem-65]]
