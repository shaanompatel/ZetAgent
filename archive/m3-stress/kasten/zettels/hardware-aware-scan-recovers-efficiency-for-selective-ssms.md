---
type: zettel
concepts: [state-space-model, selectivity, recurrence]
created: 2026-06-22
kind: distilled
---

# A hardware-aware scan recovers training efficiency for selective SSMs without materializing expanded state

Selective SSMs cannot use the global convolution form (because time-varying parameters break the convolution equivalence), so they must be computed as a recurrence. The naive recurrent implementation is inefficient not because of FLOPs — the recurrence can actually use fewer FLOPs than convolution for long sequences — but because materializing the full recurrent state h of shape (B, L, D, N) requires moving large amounts of data between slow GPU high-bandwidth memory (HBM) and the compute units, saturating memory bandwidth. Mamba's hardware-aware algorithm avoids this bottleneck through three techniques combined: (1) kernel fusion — load SSM parameters (Δ, A, B, C) directly from HBM into fast on-chip SRAM, perform all discretization and recurrence steps there, and write only the small output (B, L, D) back to HBM, so the large intermediate state (B, L, D, N) is never written to HBM at all; (2) parallel scan — a work-efficient prefix-sum algorithm parallelizes the recurrence across the sequence dimension despite the sequential dependency; (3) recomputation — intermediate states needed for backpropagation are recomputed on the backward pass rather than stored, keeping peak memory comparable to FlashAttention. The result is a scan 40× faster than a standard PyTorch implementation and faster than FlashAttention-2 beyond sequence length 2K.

## Links

- supports [[selectivity-breaks-the-global-convolution-form-of-ssms]] — the hardware-aware scan is the engineering solution to the tension this zettel names; it shows the tension can be resolved in practice without restoring the convolution form.
- exemplifies [[sequence-modeling-is-context-compression-under-a-capacity-constraint]] — the scan's avoidance of materializing the full state (B, L, D, N) in HBM is an instance of the broader compression principle: the model operates with a bounded working state rather than expanding the full context.

- qualified-by [[ssm-recurrent-state-quantization-error-accumulates-across-steps]] — the hardware-aware scan solves the training-time bandwidth bottleneck by not materializing the recurrent state in HBM; this zettel shows that inference-time cache quantization (a different bandwidth optimization) introduces a new problem — error accumulation across steps — that the training-time design cannot address.

## Sources

- [[mambda#^mamba-06]]
- [[mambda#^mamba-14]]
- [[mambda#^mamba-15]]
- [[mambda#^mamba-26]]
- [[mambda#^mamba-27]]
- [[mambda#^mamba-28]]
- [[mambda#^mamba-29]]
- [[mambda#^mamba-49]]
