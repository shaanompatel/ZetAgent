---
type: zettel
concepts: [attention, parallelism, sequence-transduction]
created: 2026-06-12
kind: distilled
---

# Transformer achieves state-of-the-art translation at a fraction of prior training cost

On WMT 2014 English-to-German, the Transformer (big) achieves 28.4 BLEU — more than 2 BLEU above the previous best (including ensembles) — at a training cost of approximately 3.3 * 10^18 FLOPs. The GNMT+RL ensemble it surpasses required roughly 1.8 * 10^20 FLOPs, making the Transformer approximately 50x cheaper to train to a better result. On English-to-French, the big Transformer achieves 41.8 BLEU at 2.3 * 10^19 FLOPs, outperforming all prior single models at less than 1/4 the training cost of the previous state-of-the-art. The efficiency gain is a direct consequence of the parallelism advantage: because attention has O(1) sequential operations per layer (compared to O(n) for recurrence), the same number of epochs requires far fewer sequential steps on modern parallel hardware, so wall-clock training time collapses. The quality gain is separate: it comes from the richer modeling capacity of full pairwise attention.

## Links

- extends [[self-attention-connects-all-positions-in-constant-hops]] — the parallelism (O(1) sequential ops) is the mechanistic source of the training efficiency advantage reported here.
- extends [[recurrence-forces-sequential-computation]] — the cost gap is the empirical magnitude of the tax that recurrence imposes on training.

## Sources

- [[attention-is-all-you-need#^aiayn-05]]
- [[attention-is-all-you-need#^aiayn-06]]
- [[attention-is-all-you-need#^aiayn-40]]
- [[attention-is-all-you-need#^aiayn-44]]
- [[attention-is-all-you-need#^aiayn-45]]
