---
type: zettel
concepts: [state-space-model, selectivity]
created: 2026-06-30
kind: distilled
---

# Mamba's architecture replaces two interleaved block types with one repeated homogeneous block

Prior state-space-model-based architectures (such as H3) and standard Transformer-style designs are typically built by interleaving two different block types — for instance, a sequence-mixing block (attention or an SSM) alternated with a separate position-wise feedforward (MLP) block. Mamba's architecture instead combines the sequence-mixing computation and an MLP-like expansion-and-gating computation into a single block design, and the model is built by simply stacking copies of this one homogeneous block, with no separate interleaved feedforward block at all. This simplification roughly halves the number of distinct block types a forward pass must execute relative to designs that alternate two kinds of blocks, while still combining a sequence-mixing operation with the gated, expanded-dimension nonlinearity an MLP block would normally contribute.

## Links

- qualified-by [[homogeneous-design-is-not-shown-empirically-necessary]] — an ablation shows hybrid (non-homogeneous) variants perform comparably, so the homogeneous design's case rests on simplicity rather than demonstrated necessity.

## Sources

- [[mambda#^mamba-46]]
- [[mambda#^mamba-47]]
- [[mambda#^mamba-48]]
