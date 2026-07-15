---
type: zettel
concepts: [positional-encoding, position, architecture]
created: 2026-07-08
kind: reframing
---

# Positional encoding converts sequence position from an architectural given to a learned representation choice

Recurrent neural networks embed position information implicitly: sequential state updates naturally respect order, and position is an inescapable architectural property. Pure attention mechanisms have no inherent notion of position, requiring explicit encoding. The Transformer injects positional information through learned or fixed sinusoidal embeddings added to token embeddings. This reframing moves position from a structural constraint into a representation choice, making it explicit and manipulable by the model.

## Links

- contextualized-by [[self-attention-removes-sequential-bottleneck]] — position encoding is the mechanism that compensates when removing recurrence removes implicit position information.
- extends [[sinusoidal-encoding-allows-extrapolation-to-longer-sequences]] — sinusoidal is one specific design for the position encoding slot.

## Sources

- [[attention-is-all-you-need#^aiayn-41]]
- [[attention-is-all-you-need#^aiayn-42]]
