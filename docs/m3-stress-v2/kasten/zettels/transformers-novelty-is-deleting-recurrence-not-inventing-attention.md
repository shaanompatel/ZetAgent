---
type: zettel
concepts: [attention, recurrence, self-attention]
created: 2026-06-30
kind: reframing
---

# The Transformer's novelty is deleting recurrence and showing attention alone suffices, not inventing attention itself

Attention mechanisms that let a decoder attend over an encoder's output already existed before this
architecture and were standard practice in sequence-to-sequence models — what those prior models
had not done was drop the recurrent backbone underneath the attention. The Transformer keeps a
structurally familiar encoder-decoder attention sub-layer (queries from the decoder, keys and
values from the encoder output) essentially unchanged from that prior practice, but replaces what
recurrence used to do — building a sequence representation — with self-attention layers instead.
The real architectural claim is therefore not "attention is a useful addition to sequence models"
(already established) but "attention alone, with no recurrence or convolution at all, is sufficient
to build the sequence representations a transduction model needs." The paper's contribution is best
understood as subtraction (removing recurrence) validated by addition (self-attention layers
covering what recurrence used to do), not as the introduction of attention as a concept.

## Links

- supported-by [[transformer-generalizes-to-constituency-parsing-without-task-specific-tuning]] — generalizing to a structurally different task with minimal retuning is evidence the architecture's value is general sequence modeling, not a translation-specific trick layered onto attention.

## Sources

- [[attention-is-all-you-need#^aiayn-06]]
- [[attention-is-all-you-need#^aiayn-25]]
- [[attention-is-all-you-need#^aiayn-65]]
