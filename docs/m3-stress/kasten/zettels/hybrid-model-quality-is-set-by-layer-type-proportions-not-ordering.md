---
type: zettel
concepts: [state-space-model, attention, transformer, sequence-modeling]
created: 2026-06-22
kind: [distilled, inference]
---

# Hybrid SSM-Transformer quality is determined by the proportions of each layer type, not their exact ordering

Ablation experiments on 130M and 840M hybrid Mamba-Transformer models show that validation loss is insensitive to the specific sequence in which Mamba-2, self-attention, and MLP layers appear, as long as two conditions hold: (1) the first layer is a Mamba layer (so the model can learn positional encoding implicitly without RoPE) and (2) the relative proportions of each layer type are kept constant. The quality-determining variable is the fraction of layers devoted to each type — optimally approximately 43% Mamba-2, 7% self-attention, 50% MLP — not whether attention layers are clustered, spread evenly, or follow a repeating block pattern. This contrasts with common assumptions in the hybrid literature, where specific block architectures (e.g., attention always followed by MLP) have been manually designed based on analogy to pure Transformers. The implication is that hybrid architecture design reduces to a two-parameter optimization problem (attention ratio and MLP ratio) for a fixed total layer count; the exact placement of layers within that budget is an implementation convenience, not a quality lever.

> agent inference: The claim that it reduces to a two-parameter problem is my synthesis of the proportion-vs-ordering finding plus the constraint that the first layer should be Mamba; the paper states the ordering insensitivity and the optimal ratios but does not explicitly frame it as "two-parameter optimization."

## Links

- extends [[hybrid-linear-recurrence-and-local-attention-are-complementary-by-failure-modes]] — the failure-mode complementarity zettel explains *why* hybrids work; this zettel adds *how to design them*: the proportion of each layer type is the key design parameter, not the specific ordering.
- contextualizes [[hybrid-ssm-transformer-exceeds-pure-transformer-at-8b-scale]] — the 8B quality result rests on this design principle: the Mamba-2-Hybrid's architecture was found via the proportion-first ablation study described here.

## Sources

- [[mamba-study#^ms-23]]
- [[mamba-study#^ms-24]]
- [[mamba-study#^ms-27]]
- [[mamba-study#^ms-39]]
