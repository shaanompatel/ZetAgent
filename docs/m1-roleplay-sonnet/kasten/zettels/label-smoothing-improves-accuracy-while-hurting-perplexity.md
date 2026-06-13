---
type: zettel
concepts: [sequence-transduction]
created: 2026-06-12
kind: distilled
---

# Label smoothing improves translation accuracy while hurting perplexity

The Transformer training uses label smoothing with epsilon = 0.1, which distributes a small amount of probability mass from the correct label to all other labels rather than training toward a hard one-hot target. The paper reports that this hurts perplexity — the model learns to be less confident — but improves BLEU score and accuracy. This is a notable tension: the standard proxy metric (perplexity, i.e., held-out log-likelihood) moves in the opposite direction from the task metric (BLEU, i.e., translation quality). It suggests that training toward maximum confidence on training labels causes a form of overconfidence that degrades generalization quality, and that distributing probability mass acts as a regularizer that improves the calibration relevant to downstream task performance. This is an instance of a more general phenomenon where the training objective and the evaluation metric can diverge in direction, making perplexity an unreliable proxy for translation quality.

## Links

- (no links to existing zettels — this is a first document, kasten is empty; claim is self-contained and connects to no prior zettels)

## Sources

- [[attention-is-all-you-need#^aiayn-43]]
- [[attention-is-all-you-need#^aiayn-50]]
