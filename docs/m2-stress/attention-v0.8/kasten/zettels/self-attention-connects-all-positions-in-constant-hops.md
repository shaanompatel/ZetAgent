---
type: zettel
concepts: [attention, path-length, sequence-modeling]
created: 2026-06-18
kind: distilled
---

# Self-attention connects all positions in constant hops

In a self-attention layer, every position can directly attend to every other position in a single operation, giving a maximum path length of O(1) between any two positions in the sequence. By contrast, recurrent layers require O(n) sequential operations to propagate information from position 1 to position n (where n is sequence length), and convolutional layers with kernel width k require O(log_k(n)) layers when stacked with dilation. Shorter forward and backward paths between positions make it easier for a model to learn long-range dependencies: gradient signals must traverse fewer steps, and signals are not diluted across many non-linear transformations. This constant path length is the Transformer's key theoretical advantage over recurrent architectures for learning long-range dependencies in sequence transduction tasks, evaluated in the context of machine translation (WMT 2014) where it achieves substantially better results than prior recurrent and convolutional models.

The O(1) path length comes at a cost: each layer requires O(n²·d) computation (all pairs of positions), compared to O(n·d²) for a recurrent layer. This trade-off is favorable when sequence length n is smaller than the model dimension d, which is typically true for word-piece and byte-pair tokenized sentences.

## Links

- contextualized-by [[removing-recurrence-makes-sequence-order-an-explicit-design-choice]] — the O(1) path-length gain is possible precisely because position order is no longer enforced by the graph; without explicit positional encoding the model would be fully permutation-invariant.
- qualified-by [[attention-quadratic-cost-trades-off-against-path-length-advantage]] — the O(1) path length advantage is contingent on affordable O(n²·d) computation; at long enough sequences this trade-off flips.
- qualified-by [[dot-product-similarity-is-a-fragile-compatibility-primitive]] — the fragility of dot-product compatibility limits how well the constant-hop connectivity actually retrieves relevant information.
- contextualized-by [[transformer-ffn-and-attention-divide-local-and-global-processing]] — the O(1) path length describes only the attention sub-layer; the full per-layer processing alternates this global mixing with local FFN transformation.
- contextualized-by [[causal-masking-decouples-parallel-training-from-sequential-inference]] — O(1) sequential operations in the decoder self-attention applies only at training time; at inference, decoding is still sequential.
- exemplifies [[attention-and-recurrence-are-points-on-a-locality-reach-continuum]] — the O(1) path-length result is what full self-attention achieves at the unconstrained-reach extreme of the locality/reach continuum.

## Sources

- [[attention-is-all-you-need#^aiayn-48]]
- [[attention-is-all-you-need#^aiayn-49]]
- [[attention-is-all-you-need#^aiayn-50]]
- [[attention-is-all-you-need#^aiayn-51]]
