---
type: zettel
concepts: [machine-translation, benchmark, state-of-art]
created: 2026-07-08
kind: distilled
---

# Transformer achieves state-of-the-art BLEU scores on WMT 2014 translation at a fraction of previous training cost

On WMT 2014 English-German, the big Transformer model achieves BLEU 28.4 (vs 26.03 for the previous best), requiring only 3.3×10¹⁸ FLOPs to train versus much higher costs for competitive baselines. On English-French, it scores 41.0 BLEU (vs 40.68 for prior work) at only 1/4 the training cost of the previous state-of-the-art. These results demonstrate that the Transformer's parallelism enables both better quality and much faster training compared to RNN and CNN-based architectures.

## Links

- supported-by [[path-length-predicts-learning-long-range-dependencies]] — lower path length enables learning dependencies that improve translation quality.
- supported-by [[single-attention-head-degrades-performance-while-too-many-heads-also-hurts]] — the 8-head design is core to the architecture achieving this quality.
- supported-by [[attention-key-dimension-dk-strongly-affects-translation-quality]] — optimal d_k=64 per head is crucial to this performance.
- supported-by [[warmup-schedule-increases-learning-rate-then-decreases-by-inverse-sqrt]] — the learning schedule enables efficient training to this quality.
- supported-by [[label-smoothing-hurts-perplexity-but-improves-bleu-and-generalization]] — label smoothing regularization improves translation quality.
- extended-by [[transformer-generalizes-to-parsing-with-minimal-task-specific-tuning]] — parsing results extend translation findings by demonstrating generalization to different task.

## Sources

- [[attention-is-all-you-need#^aiayn-59]]
- [[attention-is-all-you-need#^aiayn-60]]
- [[attention-is-all-you-need#^aiayn-61]]
