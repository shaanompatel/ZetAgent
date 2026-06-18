---
type: zettel
concepts: [attention, recurrence, sequence-transduction]
created: 2026-06-16
kind: tension
---

# Attention eliminates training sequentiality but not inference sequentiality

The Transformer's central claim is parallelization: replacing recurrence with attention removes the sequential dependency in computing hidden states, allowing all positions to be processed simultaneously during training. The paper reports dramatic training speedups — state-of-the-art quality in 12 hours on 8 GPUs vs. days for recurrent models.

However, the decoder still generates output one token at a time at inference, consuming each previously generated token as input to the next step. This is not a flaw in attention itself but a consequence of auto-regressive generation: each output position must depend on all prior output positions. Recurrence and attention both produce sequential inference for the decoder; they are equivalent in this respect.

The tension: the paper frames the parallelization benefit as central to the Transformer's advantage, but this benefit is asymmetric — it applies to training but not to decoder inference. The conclusion's stated future goal of "making generation less sequential" acknowledges this directly. What the Transformer actually eliminates is the *training-time* sequentiality of recurrence, not sequentiality as such.

## Links

- qualifies [[self-attention-connects-all-positions-in-constant-hops]] — constant path length and full parallelism hold at training time; at inference time, decoder generation remains sequential regardless of the attention mechanism.

- contextualized-by [[self-attention-connects-all-positions-in-constant-hops]] — the path-length analysis provides the framing within which the training/inference asymmetry is most visible: O(1) paths at training time vs. sequential generation at inference.
- contextualized-by [[decoder-causal-masking-preserves-auto-regressive-property]] — causal masking is the concrete mechanism that makes decoder inference sequential even when training is parallel; it fills in the "how" that this zettel identifies as an asymmetry.

## Sources

- [[attention-is-all-you-need#^aiayn-02]]
- [[attention-is-all-you-need#^aiayn-05]]
- [[attention-is-all-you-need#^aiayn-13]]
- [[attention-is-all-you-need#^aiayn-50]]
