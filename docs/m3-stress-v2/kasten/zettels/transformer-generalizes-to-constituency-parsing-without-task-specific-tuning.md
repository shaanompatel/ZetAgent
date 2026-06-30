---
type: zettel
concepts: [self-attention]
created: 2026-06-30
kind: inference
---

# The Transformer's advantage is not specific to machine translation: it generalizes to English constituency parsing with minimal task-specific tuning

English constituency parsing differs structurally from translation — the output is a tree-shaped,
strongly constrained structure significantly longer than the input — and is a task on which RNN
sequence-to-sequence models have historically struggled to reach state-of-the-art in small-data
regimes. Applying a Transformer to this task with only a small number of hyperparameter changes
(most settings carried over unchanged from the English-to-German translation base model) still
produced competitive results: it outperformed a discriminative RNN-based parser even when trained
on a small (~40K sentence) labeled dataset, and came close to the best published results in a
semi-supervised setting. Because almost no architecture- or task-specific adaptation was needed to
get this result, the Transformer's translation performance is better read as evidence of a general
sequence-modeling capability rather than a property tuned specifically for translation.

## Links

- supports [[transformers-novelty-is-deleting-recurrence-not-inventing-attention]] — generalizing to a structurally different task with minimal retuning is evidence the architecture's value is general sequence modeling, not a translation-specific trick layered onto attention.

## Sources

- [[attention-is-all-you-need#^aiayn-52]]
- [[attention-is-all-you-need#^aiayn-53]]
- [[attention-is-all-you-need#^aiayn-54]]
- [[attention-is-all-you-need#^aiayn-55]]
