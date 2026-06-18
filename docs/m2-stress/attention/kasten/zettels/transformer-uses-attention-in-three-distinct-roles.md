---
type: zettel
concepts: [attention, multi-head-attention, encoder-decoder, sequence-transduction]
created: 2026-06-16
kind: distilled
---

# Transformer uses attention in three structurally distinct roles

Multi-head attention appears three times in the Transformer with different query/key/value sources, each serving a distinct function:

1. **Encoder self-attention**: queries, keys, and values all come from the previous encoder layer. Each encoder position can attend to all positions in the previous layer, building representations that integrate context from the full input sequence.

2. **Decoder self-attention**: same structure as encoder self-attention, but causally masked — each decoder position attends only to preceding decoder positions and itself. This lets the decoder build contextual representations of the output prefix generated so far.

3. **Encoder-decoder attention**: queries come from the previous decoder layer; keys and values come from the encoder output. This allows every decoder position to attend over the entire encoder representation of the input, which is the mechanism by which the decoder reads the encoded source sequence.

These three roles are not interchangeable: (1) and (2) build representations within a sequence; (3) transfers information between sequences. The Transformer implements all of them with the same attention primitive, varying only the source of Q, K, V.

## Links

- exemplifies [[attention-is-content-addressing]] — all three attention applications are instances of content-addressed lookup: the query defines what is being sought, and the keys select which values to retrieve.
- contextualizes [[decoder-causal-masking-preserves-auto-regressive-property]] — the masking applies specifically to role (2), decoder self-attention; roles (1) and (3) are unmasked.

- contextualized-by [[self-attention-connects-all-positions-in-constant-hops]] — the path-length analysis frames why the distinction between masked and unmasked roles matters: unmasked encoder self-attention achieves O(1) path length across all positions, while masked decoder self-attention does not.

## Sources

- [[attention-is-all-you-need#^aiayn-22]]
