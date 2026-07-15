---
type: zettel
concepts: [attention, state-space-model, positional-encoding, sequence-modeling]
created: 2026-06-22
kind: [distilled, tension]
---

# Hybrid models using global (non-windowed) attention generalize beyond trained context length; windowed-attention hybrids do not

When a hybrid SSM-Transformer model uses a small number of global self-attention layers — attention that can attend over the full sequence without a window constraint — and omits explicit position encodings (RoPE), it can perform tasks accurately on contexts longer than the context lengths seen during pretraining. Experiments show 8B Mamba-2-Hybrid models (4 global attention layers, no RoPE) performing Phonebook lookup near-perfectly beyond their 4096-token training length, up to 128K tokens with continued pretraining. By contrast, hybrid models using windowed (sliding-window) attention exhibit a specific degradation zone: they maintain accuracy within the attention window size, but degrade for context lengths between the window size and the pretraining sequence length — the model has learned patterns that assume the windows are the longest relevant spans, and contexts that exceed the window but remain within training length create a poorly-handled intermediate regime. The generalization of global-attention hybrids is attributed to two causes: (1) global attention has no structural position-based limit on what it can attend to; (2) without position encodings, the model's attention computation is not anchored to absolute positions that become out-of-distribution at new lengths. The first Mamba layer serves as the implicit positional encoder, and because its recurrent structure can generalize to unseen lengths (it processes tokens one at a time regardless of total length), the whole model can handle longer contexts.

## Links

- qualifies [[hybrid-linear-recurrence-and-local-attention-are-complementary-by-failure-modes]] — the failure-mode complementarity zettel describes SWA + linear recurrence as the canonical hybrid; this zettel identifies a cost of the SWA design choice (window-range degradation zone) and shows global attention avoids it, qualifying the picture with an important design tradeoff.
- supports [[removing-recurrence-makes-order-a-learned-representation]] — the no-RoPE result supports the general claim about positional information as a design choice: in a hybrid where Mamba layers supply implicit positional information, the attention layers can be position-free, illustrating the flexibility of positional encoding as an explicit design parameter.
- qualifies [[self-attention-achieves-constant-sequential-depth-at-quadratic-sequence-cost]] — the hybrid with global attention shows that a small number of attention layers can provide position-invariant retrieval at long contexts (the O(1) depth benefit) without incurring the full O(n²) cost over all layers, because most layers remain SSM.

## Sources

- [[mamba-study#^ms-06]]
- [[mamba-study#^ms-07]]
- [[mamba-study#^ms-25]]
- [[mamba-study#^ms-26]]
- [[mamba-study#^ms-34]]
- [[mamba-study#^ms-35]]
