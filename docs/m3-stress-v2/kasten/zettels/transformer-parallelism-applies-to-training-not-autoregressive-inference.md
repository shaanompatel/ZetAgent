---
type: zettel
concepts: [self-attention, decoder-masking, sequential-computation]
created: 2026-06-30
kind: inference
---

# The Transformer's parallelism advantage applies to training, not to autoregressive inference

The Transformer's removal of recurrence lets all positions of a training example be processed
simultaneously, which is the source of its training-time parallelism and speed advantage. But the
decoder still generates output tokens one at a time at inference: its self-attention is masked so
that a position can only attend to earlier positions, and during generation each new token depends
on the tokens already produced. At training time this masking is applied to the full ground-truth
target sequence at once (so all positions train in parallel against known targets), but at
inference time there is no ground-truth sequence to mask against — tokens must be generated
sequentially, one position enabling the next. So the parallel-computation property the Transformer
is celebrated for is a training-time property; autoregressive inference remains as sequential as a
recurrent decoder's generation step, just without the recurrent hidden-state recurrence underneath
it. This suggests inference-time sequentiality, not training-time sequentiality, is the bottleneck
that remains after this paper's contribution — consistent with the paper's own closing statement
that making generation "less sequential" is a future research goal.

## Links

- contextualizes [[masked-self-attention-preserves-decoders-autoregressive-property]] — names the broader training/inference asymmetry that the masking mechanism sits inside.
- qualified-by [[no-cache-constant-state-inference-is-the-structural-negation-of-the-kv-cache]] — names a different architecture's mechanism that removes the specific growing-cache bottleneck this note identifies as the remaining cost, complicating (without overturning, since the claim is Transformer-specific) the implication that inference-time sequentiality is an unavoidable cost of sequence modeling generally.

## Sources

- [[attention-is-all-you-need#^aiayn-15]]
- [[attention-is-all-you-need#^aiayn-16]]
- [[attention-is-all-you-need#^aiayn-58]]
- [[attention-is-all-you-need#^aiayn-59]]
- [[attention-is-all-you-need#^aiayn-66]]
