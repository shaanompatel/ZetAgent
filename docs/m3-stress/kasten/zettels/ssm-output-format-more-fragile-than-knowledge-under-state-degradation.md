---
type: zettel
concepts: [state-space-model, in-context-learning, context-compression, sequence-modeling]
created: 2026-06-22
kind: [connection, inference]
---

# SSM recurrent state degradation preferentially corrupts output format before corrupting world-knowledge

Two distinct findings — SSM in-context learning failure and SSM state cache quantization — both show the same pattern: when the SSM recurrent state is degraded or insufficient, the model's ability to follow output format conventions fails before its world-knowledge fails. In the ICL case, pure SSMs (8B Mamba, Mamba-2) lag Transformers by up to 17 points on standard MMLU (which requires routing to a specific letter token) but match or exceed Transformer performance on cloze-formatted evaluation of the same questions (which allows free-form answer expression) — the knowledge is intact, the output routing is not. In the quantization case, SSM state cache quantization to FP16 causes up to 40% increase in output verbosity on code benchmarks — the model generates longer and less coherent outputs — while accuracy on benchmarks that tolerate longer outputs degrades only modestly. In both cases, the failure is specifically in output formatting and termination: the model "knows" what to say but cannot control how it says it or when to stop. The structural reason is that recurrent state compression prioritizes preserving retrievable world-knowledge (encoded robustly across the pretraining distribution) over the more transient signal that specifies output format conventions (typically a few in-context examples or the current step's format expectation). State degradation from either cause — insufficient capacity for ICL format binding, or quantization noise accumulation — preferentially loses this weaker, more context-specific signal.

> agent inference: The claim that format conventions are encoded in the SSM state more weakly than world-knowledge, making them preferentially fragile to state degradation, is my synthesis of the ICL and quantization findings. Neither paper states this explicitly. The ICL zettel (from mamba-study) interprets the routing failure as a specific deficit in content-addressed output routing. The Nemotron quantization finding (§4.3) describes verbosity increase without drawing the connection to the ICL result. The synthesis — naming both as instances of the same format-before-knowledge degradation pattern — is my inference.

## Links

- extends [[ssm-icl-gap-is-output-routing-failure-not-knowledge-gap]] — that zettel identifies output routing as the specific failure mode in the ICL case; this zettel generalizes the pattern by showing the same output-format-before-knowledge fragility appears under a completely different cause (quantization noise accumulation), suggesting it is a structural feature of bounded recurrent state rather than a specific ICL capability deficit.
- exemplifies [[sequence-modeling-is-context-compression-under-a-capacity-constraint]] — the differential fragility of format vs. knowledge under state degradation is a concrete cost of context compression: the compressed recurrent state cannot simultaneously preserve all signals at equal fidelity, and the more context-specific or recent signals (output format conventions) are preferentially lost.
- supported-by [[ssm-recurrent-state-quantization-error-accumulates-across-steps]] — the quantization finding provides the mechanistic basis for why output format is fragile: quantization error accumulates over decoding steps, and format signals that depend on maintaining a precise state across multiple generation steps are more exposed to this accumulation than world-knowledge that is encoded in early layers independently of the cache state.

## Sources

- [[nemotron#^nem-60]]
- [[nemotron#^nem-66]]
- [[mamba-study#^ms-11]]
- [[mamba-study#^ms-12]]
- [[mamba-study#^ms-14]]
