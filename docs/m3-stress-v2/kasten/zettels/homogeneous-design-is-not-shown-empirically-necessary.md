---
type: zettel
concepts: [state-space-model, selectivity]
created: 2026-06-30
kind: tension
---

# The homogeneous, attention-free block design is an architectural simplification, not a demonstrated empirical necessity

Mamba's single repeated block design is presented as a simplification relative to architectures that interleave a sequence-mixing block with a separate MLP block or with attention. But an ablation comparing this homogeneous design against hybrid architectures that interleave the selective SSM block with a small number of attention or ordinary MLP blocks finds the hybrids perform comparably to, and in some configurations slightly better than, the fully homogeneous design at matched parameter count. This means the case for the homogeneous block is one of architectural simplicity and efficiency (fewer distinct components, easier to implement and scale uniformly) rather than one of demonstrated performance necessity — the data does not show that mixing in attention or MLP blocks costs quality, only that doing without them is not required to retain it.

## Links

- qualifies [[mamba-replaces-two-interleaved-block-types-with-one-homogeneous-block]] — the simplification is real architecturally, but the ablation shows it is not empirically forced; hybrids remain competitive.

## Sources

- [[mambda#^mamba-108]]
- [[mambda#^mamba-109]]
