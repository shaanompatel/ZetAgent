---
type: zettel
concepts: [hardware-aware-algorithm, state-space-model, attention]
created: 2026-06-18
kind: inference
---

# Memory bandwidth bottleneck motivates hardware-aware scan and FlashAttention alike

Modern GPU accelerators are memory-bandwidth-bound for most deep learning operations — the limiting resource is not floating-point compute but the rate at which data can be transferred between slow high-bandwidth memory (HBM) and fast on-chip SRAM. This insight underlies two otherwise-different algorithmic innovations: FlashAttention (for Transformer attention) and Mamba's hardware-aware selective scan (for SSMs). FlashAttention avoids materializing the full attention matrix in HBM by tiling the computation in SRAM. Mamba's selective scan avoids materializing the full expanded hidden state (shape B×L×D×N, which is large when N, the state dimension, is non-trivial) by loading the SSM parameters (Δ, A, B, C) from HBM into SRAM, performing discretization and the recurrence entirely in SRAM, and writing only the outputs back to HBM. In both cases, the recomputation trick (recomputing intermediate values on the backward pass rather than saving them) keeps memory requirements at the level of the inputs/outputs rather than intermediates. The design principle is the same: the efficient algorithm is not the one with fewest FLOPs, but the one that minimizes HBM traffic.

> agent inference: This suggests a general principle: any operation whose naive implementation materializes a large intermediate tensor — attention matrices, SSM state expansions, convolution maps — is a candidate for a hardware-aware implementation that keeps intermediates in SRAM and recomputes on the backward pass.

## Links

- parallels [[selective-ssm-inference-uses-constant-memory-independent-of-sequence-length]] — both insights concern avoiding materialization of large intermediate structures (attention matrices / expanded SSM state) on GPU; the common structure is: keep the intermediate in fast SRAM, only write compact results to HBM.

## Sources

- [[mambda#^mam-31]]
- [[mambda#^mam-32]]
- [[mambda#^mam-33]]
- [[mambda#^mam-36]]
