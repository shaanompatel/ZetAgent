---
type: zettel
concepts: [attention, recurrence, path-length, sequence-transduction]
created: 2026-06-15
kind: tension
---

# Distance-invariance vs. locality as default for sequence modeling is unresolved

Recurrent and convolutional sequence models embed a locality prior: nearby positions interact more cheaply, and distant dependencies require either many steps (recurrence) or many stacked layers (convolution). Attention discards this prior entirely and re-injects position as an explicit learned signal (positional encoding), giving every position equal access to every other — distance-invariance. The Transformer paper presents this as an unambiguous gain on translation benchmarks, but the tension is real: locality is not merely a computational convenience. Locality is also a structural hypothesis about natural language (nearby words are more likely to be syntactically related) and images (neighboring pixels are more likely to be coherent). Removing it and asking the model to re-learn it from scratch may work in translation, where training data is large, but the Transformer's own paper notes that for very long sequences, restricted (local) attention is a sensible future direction — partially conceding that full distance-invariance carries unnecessary cost. The constituency parsing experiment, where a Transformer without structural priors still outperforms most RNN-based parsers, is evidence that the locality prior may be overrated; but the limited training data caveat (only 40K sentences for WSJ-only) complicates the comparison.

> agent inference: the tension between locality-as-prior and distance-invariance-as-flexibility is implicit in the paper's own design choices and caveats; the paper does not frame it as a tension explicitly.

## Links

- qualifies [[content-addressing-trades-locality-for-distance-invariance]] — this zettel names an open question about whether the trade is always beneficial, tempering the clean framing of that note.
- qualifies [[self-attention-connects-all-positions-in-constant-sequential-operations]] — O(1) path length is the architectural statement of the distance-invariance choice; this zettel asks whether distance-invariance is always the right choice.
- contextualized-by [[self-attention-quadratic-cost-is-the-price-of-distance-invariance]] — the computational cost of full distance-invariance is one of the concrete reasons the tension is real; local attention is a way to walk back from full distance-invariance.

## Sources

- [[attention-is-all-you-need#^aiayn-35]]
- [[attention-is-all-you-need#^aiayn-33]]
- [[attention-is-all-you-need#^aiayn-49]]
- [[attention-is-all-you-need#^aiayn-50]]
