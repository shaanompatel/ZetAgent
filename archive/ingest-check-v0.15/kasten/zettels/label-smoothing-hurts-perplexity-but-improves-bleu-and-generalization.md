---
type: zettel
concepts: [regularization, label-smoothing, training]
created: 2026-07-08
kind: distilled
---

# Label smoothing reduces confidence in training labels, hurting perplexity but improving BLEU score and generalization

During Transformer training, label smoothing with value ε_ls=0.1 is applied, which softens the one-hot target labels by distributing probability mass to non-target classes. This regularization technique reduces the model's overconfidence during training, hurting standard perplexity metrics but improving downstream BLEU score and accuracy on held-out data. This suggests label smoothing acts as a form of implicit regularization that improves the model's ability to generalize beyond the training distribution.

## Links

- supports [[transformer-achieves-state-of-art-translation-with-lower-training-cost]] — label smoothing is one of the regularization techniques enabling this translation quality.

## Sources

- [[attention-is-all-you-need#^aiayn-58]]
