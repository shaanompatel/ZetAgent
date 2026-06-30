---
type: zettel
concepts: [attention, multi-head-attention]
created: 2026-06-22
kind: distilled
---

# Scaled dot-product attention divides by √d_k to prevent softmax saturation

In the Transformer's attention mechanism, query-key dot products are divided by √d_k before applying softmax, where d_k is the dimensionality of the key and query vectors. The justification is variance control: if the components of a query vector q and a key vector k are independent with mean 0 and variance 1, their dot product has variance d_k. At large d_k, this variance pushes dot products into regions where the softmax output has extremely small gradients (near-zero for all but the largest input), effectively collapsing to a hard argmax and impeding learning. Dividing by √d_k normalizes the variance back to 1 and keeps the softmax in a useful gradient region. Additive attention (which uses a feed-forward network for compatibility) does not have this problem and outperforms unscaled dot-product attention at large d_k — but scaled dot-product attention is far faster in practice because matrix multiplication is highly optimized.

## Links

- exemplifies [[attention-is-content-addressing-over-key-value-memory]] — this mechanism is a concrete instantiation of content-addressing: query-key dot products are the similarity function, values are the payloads, and softmax produces the content-addressed mixture.
- supports [[dot-product-compatibility-is-a-fragile-design-choice]] — the need for a √d_k correction to prevent softmax saturation is part of the evidence base for the fragility inference.
- extended-by [[multi-head-attention-enables-parallel-subspace-specialization]] — multi-head attention builds on scaled dot-product attention as its per-head building block, adding the parallel-projection architecture on top.

## Sources

- [[attention-is-all-you-need#^aiayn-18]]
- [[attention-is-all-you-need#^aiayn-19]]
- [[attention-is-all-you-need#^aiayn-20]]
