---
type: zettel
concepts: [recurrence, positional-encoding, sequence-transduction]
created: 2026-06-12
kind: synthesis
---

# Dropping recurrence makes position a learned choice

Recurrent architectures encode token order structurally: the sequential state-update chain ensures that h_t always reflects a specific causal history up to position t. Order is not represented — it is the architecture's skeleton. When recurrence is removed, this implicit encoding disappears and position becomes something the model must be told about explicitly through positional encodings added to the input embeddings. But this shift is a gain as much as a loss: position is now a *representational choice* subject to design. The Transformer paper experiments with sinusoidal encodings and learned embeddings and finds them equivalent in performance, suggesting the specific positional signal matters less than its presence. More importantly, the positional information can in principle be redesigned — made relative, learned differently, extended to new modalities — in ways that are impossible when order is baked into the recurrence itself.

## Links

- extends [[recurrence-forces-sequential-computation]] — removing recurrence eliminates the sequential constraint but forces explicit treatment of what recurrence encoded implicitly.
- extended-by [[sinusoidal-and-learned-positional-encodings-are-empirically-equivalent]] — the empirical result that the specific positional encoding form barely matters is evidence that position-as-representation is flexible.
- extended-by [[positional-encoding-converts-position-from-architecture-to-representation]] — this note elaborates why the shift from structural to representational position is architecturally significant.

## Sources

- [[attention-is-all-you-need#^aiayn-29]]
- [[attention-is-all-you-need#^aiayn-31]]
- [[attention-is-all-you-need#^aiayn-32]]
