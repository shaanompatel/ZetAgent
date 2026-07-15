---
type: zettel
concepts: [generalization, constituency-parsing, architecture]
created: 2026-07-08
kind: distilled
---

# Transformer architecture generalizes to English constituency parsing with minimal task-specific tuning, achieving competitive results

When trained on English constituency parsing (a different task from translation with structural constraints and no beam search), the Transformer with minimal hyperparameter changes achieves 91.3 F1, competitive with state-of-the-art and substantially outperforming RNN sequence-to-sequence baselines on the same data. This generalization suggests the Transformer's self-attention mechanism is not specialized to translation but is a generally powerful architecture for sequence-structure tasks.

## Links

- supported-by [[self-attention-removes-sequential-bottleneck]] — successful parsing demonstrates the generality of pure attention.
- extends [[transformer-achieves-state-of-art-translation-with-lower-training-cost]] — parsing results extend and demonstrate the power shown by translation results.

## Sources

- [[attention-is-all-you-need#^aiayn-69]]
- [[attention-is-all-you-need#^aiayn-70]]
- [[attention-is-all-you-need#^aiayn-71]]
- [[attention-is-all-you-need#^aiayn-72]]
