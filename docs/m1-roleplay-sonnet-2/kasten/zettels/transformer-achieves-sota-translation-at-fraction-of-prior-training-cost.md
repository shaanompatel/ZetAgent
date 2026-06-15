---
type: zettel
concepts: [attention, sequence-transduction, parallelism]
created: 2026-06-15
kind: distilled
---

# Transformer achieves state-of-the-art translation at a fraction of prior training cost

On WMT 2014 English-to-German translation (a standard machine translation benchmark), the Transformer big model achieves 28.4 BLEU — more than 2.0 BLEU above the previous best including ensembles — while requiring 3.5 days on 8 P100 GPUs, estimated at 2.3×10^19 FLOPs training cost. The nearest competitor (GNMT + RL Ensemble) required 1.1×10^21 FLOPs to achieve 26.30 BLEU, roughly 50× more compute. On WMT 2014 English-to-French, the big model achieves 41.8 BLEU, also at less than 1/4 the training cost of the previous state-of-the-art single model. The base Transformer model (65M parameters) alone surpasses all previously published single models and ensembles on EN-DE while costing only 3.3×10^18 FLOPs. These results are confined to the 2014 WMT datasets and were evaluated using BLEU, a machine-translation quality score that measures n-gram overlap with human references; BLEU is an imperfect proxy for translation quality.

## Links

- supported-by [[self-attention-connects-all-positions-in-constant-sequential-operations]] — constant sequential operations per layer is the mechanism enabling the parallel training that makes the Transformer's lower training cost possible.
- supported-by [[removing-recurrence-makes-sequence-order-a-learned-representation-choice]] — dropping recurrence removes the sequential computation bottleneck and enables the training-time parallelism that underlies the cost efficiency.
- contradicts [[recurrence-sequentiality-bottlenecks-training-at-long-sequence-lengths]] — the Transformer's training cost advantage is the empirical confirmation that the sequential bottleneck predicted by recurrence is indeed paying the cost that recurrence-based architectures incur.

## Sources

- [[attention-is-all-you-need#^aiayn-03]]
- [[attention-is-all-you-need#^aiayn-04]]
- [[attention-is-all-you-need#^aiayn-42]]
- [[attention-is-all-you-need#^aiayn-43]]
