---
type: zettel
concepts: [attention, recurrence, sequence-modeling, path-length]
created: 2026-06-18
kind: inference
---

# Attention and recurrence are points on a locality/reach continuum, not categorically different models

Full self-attention gives global reach (O(1) path length) at quadratic cost; recurrence gives local-to-global propagation at linear cost but requires O(n) sequential steps. The Transformer paper's proposed extension — restricted self-attention that attends only to a neighborhood of size r, recovering O(r·n·d) complexity and O(n/r) maximum path length — reveals that attention is not categorically different from recurrence in kind. Restricted attention at r=1 reduces to something structurally similar to a convolutional layer; restricted attention at r=n is full self-attention. Similarly, recurrence with a large hidden state can in principle carry long-range information, just inefficiently. Both mechanisms navigate the same fundamental trade-off between locality (cheap, lossy for long-range) and global reach (expensive, lossless for long-range). The Transformer paper's clean dichotomy — attention is better because it gives constant path length — obscures that the property only holds for full attention, and full attention only scales if sequences are short.

> agent inference: This suggests that the right frame for evaluating sequence models is not "attention vs. recurrence" but "where on the locality/reach/cost frontier does this model operate?" Later architectures (sparse attention, linear attention, state-space models) are all different points on that frontier, not escapes from it.

## Links

- supported-by [[attention-quadratic-cost-trades-off-against-path-length-advantage]] — the restricted-attention fallback reproduces the locality/reach trade-off that recurrence embodies, suggesting the two are not categorically different.
- generalizes [[self-attention-connects-all-positions-in-constant-hops]] — the O(1) path-length claim holds for full self-attention, which is one extreme point on the continuum; the general claim is about the trade-off space, not any one mechanism's position in it.

## Sources

- [[attention-is-all-you-need#^aiayn-48]]
- [[attention-is-all-you-need#^aiayn-52]]
- [[attention-is-all-you-need#^aiayn-53]]
- [[attention-is-all-you-need#^aiayn-56]]
