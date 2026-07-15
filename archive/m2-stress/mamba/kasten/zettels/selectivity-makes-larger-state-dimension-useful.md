---
type: zettel
concepts: [selective-ssm, state-space-model, sequence-compression]
created: 2026-06-18
kind: reframing
---

# Selectivity makes larger state dimension useful

Increasing the SSM state dimension N — the size of the hidden state per channel — only improves model quality when B and C are also selective (input-dependent). With constant (LTI) B and C, increasing N from 1 to 16 yields negligible perplexity improvement on language modeling. With selective B and C, increasing N from 1 to 16 yields a perplexity improvement of over 1.0 point at a cost of only 1% additional parameters. This interaction effect reveals that the state dimension N is not simply a model-size parameter: it is *usable context memory capacity*, and its value depends entirely on whether the model can selectively read and write different portions of it. Without selectivity, all state slots evolve together under the same fixed dynamics — the capacity is there but cannot be differentiated. With selective B and C, different state slots can be written and read independently based on input content, so additional slots represent genuinely additional independent memory capacity. This reframes the design choice of N as a question about memory access patterns, not raw capacity.

## Links

- supports [[lti-constraint-prevents-content-based-context-selection]] — the ablation makes the LTI constraint concrete: not only does it prevent content-based routing, it also wastes capacity that would otherwise be usable.
- qualifies [[sequence-modeling-is-context-compression-under-a-capacity-constraint]] — the effective capacity of a recurrent model's state is not equal to its nominal size N; it depends on whether the model can selectively use its state, meaning the compression-quality bound in the core tradeoff is tighter than N alone implies.
- supported-by [[selective-ssm-inference-uses-constant-memory-independent-of-sequence-length]] — the practical viability of small N at inference depends on selectivity making N=16 sufficient; inference efficiency and model quality are thus jointly optimized by the selective mechanism.

## Sources

- [[mambda#^mam-76]]
- [[mambda#^mam-77]]
- [[mambda#^mam-29]]
