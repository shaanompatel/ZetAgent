---
type: zettel
concepts: [transformer, sequence-modeling]
created: 2026-06-22
kind: inference
---

# The Transformer's training cost advantage matters more than its BLEU improvement

The Transformer achieves state-of-the-art BLEU scores on English-German and English-French translation in 2017, but it also trains at a fraction of the cost of prior models: the big Transformer reaches 41.0 BLEU on English-French at less than one quarter the training compute of the previous state-of-the-art. The base model outperforms all prior published models and ensembles at an even smaller fraction of cost. A BLEU improvement of 2 points matters for benchmarking, but an order-of-magnitude training cost reduction matters for who can do research: it determines whether groups without massive compute clusters can train competitive models, run ablations, and explore architecture variants. The training efficiency gain is therefore not just an operational footnote — it is a structural shift in the research landscape, making frontier sequence modeling accessible to a wider range of laboratories. This is an inference about the significance of the result, not a claim the paper makes; the paper notes the training costs but does not frame them as a democratization effect.

> agent inference: The claim about research access is an inference about the significance of the cost numbers relative to the field at the time. The paper states the cost figures; the interpretation of their structural effect on research is mine.

## Links

- contextualizes [[self-attention-achieves-constant-sequential-depth-at-quadratic-sequence-cost]] — the O(1) sequential depth and resulting parallelism is the architectural basis for the training cost advantage; this zettel gives the practical significance of that structural property.

## Sources

- [[attention-is-all-you-need#^aiayn-49]]
- [[attention-is-all-you-need#^aiayn-50]]
- [[attention-is-all-you-need#^aiayn-51]]
