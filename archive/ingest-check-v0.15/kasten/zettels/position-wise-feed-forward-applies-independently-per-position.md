---
type: zettel
concepts: [feed-forward, position-wise, transformer]
created: 2026-07-08
kind: distilled
---

# Position-wise feed-forward networks apply the same transformation independently to each sequence position

After attention in each transformer layer, a fully-connected feed-forward network is applied identically to each sequence position. The network consists of two linear transformations separated by a ReLU: FFN(x) = max(0, xW₁ + b₁)W₂ + b₂. The inner layer has dimension d_ff=2048 while output dimension is d_model=512. This is equivalent to two 1×1 convolutions, and allows the model to perform non-linear transformations on representations at each position independently.

## Links

- contextualized-by [[transformer-uses-stacked-identical-layers-with-residuals-and-normalization]] — position-wise FFN is the second sub-layer in each encoder/decoder stack.

## Sources

- [[attention-is-all-you-need#^aiayn-35]]
- [[attention-is-all-you-need#^aiayn-36]]
- [[attention-is-all-you-need#^aiayn-37]]
