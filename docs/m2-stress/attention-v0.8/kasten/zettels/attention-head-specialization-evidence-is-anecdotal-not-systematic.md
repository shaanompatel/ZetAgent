---
type: zettel
concepts: [multi-head-attention, attention]
created: 2026-06-18
kind: tension
---

# The claim that attention heads specialize on distinct linguistic tasks rests on anecdotal visualization evidence

The Transformer paper argues that individual attention heads "clearly learn to perform different tasks," pointing to appendix figures showing heads apparently performing anaphora resolution (head attending "its" → "Law"), long-range verb-phrase dependency tracking, and structurally distinct attention patterns. This claim is significant because it provides face validity for the multi-head design: heads are meant to attend to different representation subspaces, and the visualizations are offered as evidence they do. However, the evidence consists of three attention visualizations from a single trained model, selected from a single layer (layer 5 of 6), for a handful of example sentences. The paper does not report any systematic analysis — no probing over a large test set, no ablation showing that removing heads reduces specific linguistic capabilities, no measurement of head-to-task correspondence across examples. The claim is stated categorically ("clearly learned") from cherry-picked illustrations.

The tension is that the multi-head design's empirical motivation (subspace specialization) is supported by anecdote, not rigorous analysis. Whether specialization is systematic, consistent across inputs, or necessary for the performance gains is left unaddressed.

## Links

- qualifies [[multi-head-attention-achieves-subspace-diversity-at-constant-cost]] — the empirical motivation for diverse subspaces (heads learn distinct tasks) rests on visualization evidence that is suggestive but not systematically verified.

## Sources

- [[attention-is-all-you-need#^aiayn-54]]
- [[attention-is-all-you-need#^aiayn-78]]
- [[attention-is-all-you-need#^aiayn-79]]
- [[attention-is-all-you-need#^aiayn-80]]
- [[attention-is-all-you-need#^aiayn-81]]
- [[attention-is-all-you-need#^aiayn-82]]
