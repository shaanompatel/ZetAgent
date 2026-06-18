---
type: zettel
concepts: [attention, content-addressing]
created: 2026-06-16
kind: reframing
---

# Attention is content-addressing

An attention function computes its output by retrieving values weighted by the similarity between a query and a set of keys. This is content-addressing: the lookup is keyed on *what* the query resembles, not on *where* in the sequence a value lives. The attention weight for each value is determined by how compatible the query is with the corresponding key — a soft, differentiable version of the associative retrieval found in classical content-addressable memories.

This framing makes explicit something the mechanistic description obscures: attention has no notion of position. Two values at arbitrary distances are equally reachable if their keys match the query equally well. Position enters only by injection (positional encodings), not by architectural default. The locality bias of recurrence and convolution is entirely absent.

The abstraction is useful because it applies beyond sequence models: any mechanism that routes computation by content similarity rather than fixed position is an instance of content-addressing. Future architectures that retrieve from stores, memories, or knowledge bases by query-key matching sit in the same conceptual space.

## Links

- generalizes [[scaled-dot-product-attention-divides-by-sqrt-dk]] — the scaled dot-product formula is one concrete instantiation of content-addressing, with dot-product similarity as the compatibility function.
- contextualizes [[removing-recurrence-makes-position-an-explicit-choice]] — content-addressing is why position must be injected: the mechanism has no implicit positional structure to rely on.

- contextualized-by [[removing-recurrence-makes-position-an-explicit-choice]] — the synthesis zettel uses content-addressing to explain why position must be injected: content-addressing is position-blind, so position is absent by default.
- qualified-by [[dot-product-similarity-is-a-fragile-compatibility-primitive]] — the specific dot-product compatibility function used in practice is fragile, complicating the clean content-addressing framing.
- extended-by [[multi-head-attention-enables-subspace-diversity]] — multi-head attention extends content-addressing by running multiple compatibility functions in parallel subspaces rather than one.
- generalizes [[transformer-uses-attention-in-three-distinct-roles]] — the three attention roles are all instances of content-addressing with different query/key/value sources.

## Sources

- [[attention-is-all-you-need#^aiayn-14]]
- [[attention-is-all-you-need#^aiayn-15]]
