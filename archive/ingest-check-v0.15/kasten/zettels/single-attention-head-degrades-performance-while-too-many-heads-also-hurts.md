---
type: zettel
concepts: [multi-head-attention, ablation]
created: 2026-07-08
kind: distilled
---

# Transformer performance on translation is optimal with 8 attention heads; single head degrades by 0.9 BLEU while too many heads (16, 32) also reduce quality

Ablation experiments show that the choice of 8 attention heads (with d_k=64) is a genuine optimum for the Transformer architecture. A single attention head reduces BLEU by 0.9 points on English-German translation, suggesting that multiple parallel attention subspaces are necessary for capturing diverse relationships. Conversely, increasing beyond 8 heads also hurts performance, likely because the per-head dimensionality becomes too constrained. This suggests multi-head attention is not merely "more is better" parallelism but a specific architectural balance.

## Links

- supported-by [[multi-head-attention-trades-dimensionality-for-parallelism]] — the benefit of multiple heads is demonstrated by the degradation when using a single head.
- supports [[transformer-achieves-state-of-art-translation-with-lower-training-cost]] — the 8-head choice is foundational to achieving translation quality.

## Sources

- [[attention-is-all-you-need#^aiayn-63]]
- [[attention-is-all-you-need#^aiayn-64]]
