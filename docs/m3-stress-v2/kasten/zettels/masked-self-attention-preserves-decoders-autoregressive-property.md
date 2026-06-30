---
type: zettel
concepts: [decoder-masking, self-attention]
created: 2026-06-30
kind: distilled
---

# Masking the decoder's self-attention to block leftward-future positions preserves the autoregressive property

In the Transformer's decoder, the self-attention sub-layer is modified so that a position cannot
attend to any subsequent position — illegal connections (a position attending to a later one) are
set to negative infinity before the softmax, so they receive zero weight. Combined with the output
embeddings being offset by one position, this ensures that the model's prediction for position i
can depend only on the known outputs at positions earlier than i, never on positions at or after i.
This masking is what lets the decoder be trained efficiently against a full target sequence at
once (every position's prediction is computed in parallel, but only from legally-visible earlier
positions) while still matching the causal, one-token-at-a-time structure required at generation
time.

## Links

- contextualized-by [[transformer-parallelism-applies-to-training-not-autoregressive-inference]] — this mechanism is what gives the decoder train-time parallelism while still committing it to sequential generation at inference.
- parallels [[learned-gating-and-explicit-masking-both-prevent-illegitimate-cross-position-flow]] — both notes describe a mechanism solving the same illegitimate-information-flow problem; the other note names the structurally different (learned-gate vs. explicit-mask) way a different architecture family solves it.

## Sources

- [[attention-is-all-you-need#^aiayn-15]]
- [[attention-is-all-you-need#^aiayn-25]]
