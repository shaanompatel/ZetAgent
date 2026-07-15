---
type: literature
source-file: corpus/mambda.pdf
title: "Mamba: Linear-Time Sequence Modeling with Selective State Spaces"
authors: [Gu, Dao]
year: 2023
ingested: 2026-06-22
status: distilled
---

# Mamba: Linear-Time Sequence Modeling with Selective State Spaces — literature notes

Notes follow the document, grouped by region. **Source notes** (plain bullets) restate what the document says and carry a page/section anchor + block ID. **Reader notes** (`> <tag>:` blockquote asides) are the agent's own thinking and carry a block ID; an anchor only when a span prompted them.

## Abstract / Introduction (p.1–2)

- Foundation models based on Transformers dominate sequence modeling, but self-attention is computationally inefficient on long sequences due to its quadratic scaling with context length and its requirement to explicitly store the full KV cache during inference. (p.1, §1) ^mamba-01
- Subquadratic alternatives (linear attention, gated convolutions, SSMs) have not matched Transformers on language because they cannot perform *content-based* reasoning — selecting which tokens to focus on based on what they contain, not where they are. (p.1, §1) ^mamba-02
  > connection: This is the Transformer's quadratic-cost problem seen from the other side: the existing efficient alternatives trade away exactly the property (content-addressing) that makes attention effective. The existing zettel `attention-quadratic-cost-defines-a-decade-of-efficiency-research` named the research agenda this paper is answering. ^mamba-03
- The key insight: the weakness of prior efficient models is their inability to perform *input-dependent* selection — they cannot selectively propagate or forget information along the sequence dimension based on the current token. (p.1, §1) ^mamba-04
- Mamba addresses this by making SSM parameters (B, C, Δ) functions of the input, turning time-invariant (LTI) SSMs into time-varying ones. This gives the model the ability to filter out irrelevant inputs and remember relevant ones indefinitely. (p.1–2, §1) ^mamba-05
- Making parameters input-dependent breaks the global convolution trick (time-invariance is what allows the convolution form); Mamba solves this with a hardware-aware algorithm that computes the selective SSM recurrently using a scan but avoids materializing the expanded state in GPU HBM, keeping it instead in faster SRAM. (p.2, §1) ^mamba-06
  > question: The hardware trick is doing real work here — this is not just an architectural insight but also a systems engineering contribution that makes the architectural insight viable at all. Does the algorithmic contribution generalize to other input-dependent architectures, or is it specific to this scan structure? ^mamba-07
- The resulting Mamba architecture achieves 5× higher inference throughput than Transformers of the same size and linear (not quadratic) scaling in sequence length during training. On language modeling, a 3B Mamba model outperforms Transformers of the same size and matches Transformers twice its size. (p.2, §1) ^mamba-08

> comment: The paper's claim structure is interesting: they identify a key weakness (content-based reasoning absent from LTI models), fix it mechanistically (input-dependent parameters), address the engineering consequence (hardware-aware scan), and then validate across multiple modalities. That is a clean architecture paper structure. ^mamba-09

## §2 State Space Models (p.2–4)

- Structured state space models (S4/SSMs) define a sequence-to-sequence transformation through a latent state h, governed by four parameters (Δ, A, B, C): the continuous dynamics h'(t) = Ah(t) + Bx(t), y(t) = Ch(t) are discretized to obtain the recurrence h_t = Ā·h_{t-1} + B̄·x_t, y_t = C·h_t. (p.2–3, §2) ^mamba-10
- SSMs can be computed as either a linear recurrence (efficient for autoregressive inference, one step at a time) or as a global convolution (efficient for training, where the whole sequence is available). The convolution kernel K = (CB, CAB̄, CA²B̄, ...) encodes the full impulse response. (p.3, §2) ^mamba-11
  > connection: This dual-mode property — convolution for training, recurrence for inference — is structurally parallel to the Transformer's train/inference asymmetry via causal masking. Both architectures exploit a different representation for training vs. generation. ^mamba-12
- **Linear Time Invariance (LTI):** the parameters (Δ, A, B, C) are fixed for all time steps, meaning the dynamics do not change based on the input content. All prior structured SSMs are LTI. This makes them equivalent to linear recurrences or global convolutions. (p.3–4, §2) ^mamba-13
- The fundamental efficiency bottleneck of SSMs: computing the full recurrence naively requires materializing the state h of size (B, L, D, N), which is much larger (by factor N, the state dimension) than input/output of size (B, L, D). Prior LTI models avoid this by using the convolution form, which bypasses state materialization. (p.4, §2) ^mamba-14
  > question: So the efficiency problem with selective SSMs is not the FLOPs (recurrent mode can actually use fewer FLOPs than convolution for long sequences with small N) but the memory bandwidth — materializing the large intermediate state saturates HBM bandwidth. The hardware-aware algorithm is specifically a memory-bandwidth fix, not a FLOP fix. ^mamba-15
- The term "SSM" in this paper refers specifically to the class of structured SSMs (S4 and derivatives), not the broad class of state-space models from control theory (which includes Kalman filters, HMMs, MDPs). (p.4, §2) ^mamba-16

## §3.1 Motivation: Selection as Compression (p.5)

- Sequence modeling is fundamentally about *compressing context into a smaller state*. Attention is effective but inefficient because it does not compress at all — the KV cache must store the entire context. Recurrent models are efficient because they have a finite state, but their effectiveness is limited by how well they compress. (p.5, §3.1) ^mamba-17
  > comment: This is an extremely clean framing. It positions the efficiency–effectiveness tradeoff as a single axis (compression quality) rather than as two separate desiderata. The ideal model compresses context well *and* selectively. ^mamba-18
- Two synthetic tasks reveal the failure mode of LTI models: (1) **Selective Copying** — like the standard Copying task but with random spacing between input and output positions, requiring content-aware selection of which tokens to copy; (2) **Induction Heads** — associative recall requiring the model to retrieve a token based on a context-dependent lookup. Both require input-dependent filtering that LTI models cannot perform. (p.5, §3.1) ^mamba-19
- LTI models fail Selective Copying because, from the convolutional view, global convolutions can solve standard Copying (by constructing a kernel of the right length) but cannot handle variable spacing because the kernel positions are fixed. From the recurrent view, the constant A̅, B̅ transitions cannot selectively update the state based on content. (p.5, §3.1) ^mamba-20
- The authors propose **selectivity** as the fundamental principle for building sequence models: the ability to focus on or filter out inputs in an input-dependent way along the sequence dimension. This controls how information propagates or interacts along sequence length. (p.5, §3.1) ^mamba-21
  > comment: Selectivity as defined here is specifically the *sequence-dimension* interaction property. This distinguishes it from architectural gating (multiplicative interactions within a position's representation, which the paper explicitly argues is different — Appendix A). ^mamba-22

## §3.2 Improving SSMs with Selection (p.5–6)

- Selection is incorporated by making B, C, and Δ functions of the input x (Algorithm 2 vs. Algorithm 1). Concretely: s_B(x) = Linear_N(x), s_C(x) = Linear_N(x), s_Δ(x) = Broadcast_D(Linear_1(x)), and τ_Δ = softplus. This changes the parameters from shape (D, N) to (B, L, D, N) — now varying per input token. (p.5–6, §3.2) ^mamba-23
- Making parameters input-dependent loses the equivalence to global convolutions (equation 3b), which required time-invariance. The model can now only be computed as a recurrence (scan), not as a convolution. (p.5–6, §3.2) ^mamba-24
  > connection: This is a direct tradeoff: the property that makes SSMs efficiently trainable (the convolution form) is exactly what selectivity removes. The hardware-aware algorithm exists entirely to recover that lost training efficiency. ^mamba-25

## §3.3 Efficient Implementation: Hardware-Aware Selective Scan (p.6–7)

- The main efficiency challenge: the naive recurrent computation requires materializing the expanded state h of shape (B, L, D, N), which for large N and long sequences dominates GPU HBM memory usage and bandwidth. (p.6, §3.3) ^mamba-26
- The hardware-aware solution uses three classical techniques: kernel fusion, parallel scan, and recomputation. Key insight: load SSM parameters (Δ, A, B, C) directly from slow HBM to fast SRAM, perform the discretization and recurrence scan in SRAM, and only write the final output (B, L, D) back to HBM — the large intermediate state is never materialized in HBM. (p.6–7, §3.3) ^mamba-27
- The sequential nature of the recurrence is overcome using a parallel scan algorithm (work-efficient prefix-sum). This allows parallelization across the sequence dimension even though each step depends on the previous. (p.7, §3.3) ^mamba-28
- For backpropagation, intermediate states (needed for gradients) are recomputed on the backward pass rather than stored — the recomputation technique. This keeps memory requirements comparable to an optimized Transformer with FlashAttention. (p.7, §3.3) ^mamba-29
  > comment: The recomputation-for-memory trick here parallels FlashAttention's core insight: trade extra compute on the backward pass to avoid storing large intermediates. Different mechanism, same principle — bandwidth is more often the bottleneck than FLOPs. ^mamba-30

## §3.4 The Mamba Architecture (p.7–8)

- The Mamba architecture block combines the H3 architecture (SSM sandwiched by gated connections) with the MLP block from Transformers into a single, homogeneous block. Instead of alternating SSM and MLP blocks, Mamba repeats a single block type. (p.7, §3.4) ^mamba-31
- The Mamba block expands the model dimension D by a factor E=2 for most parameters (linear projections), then applies the selective SSM on the expanded dimension. The SSM itself contributes fewer parameters than the projections. This design matches the 12D² parameters of Transformer MHA+MLP blocks. (p.7–8, §3.4) ^mamba-32

## §3.5 Properties of Selection Mechanisms (p.8–9)

- Selectivity enables three mechanistic effects: (1) **Variable spacing** — filtering out noise tokens between tokens of interest, including filler words in language; (2) **Filtering context** — resetting state to ignore irrelevant history, enabling performance to improve monotonically with context length; (3) **Boundary resetting** — resetting state at boundaries between independent sequences, unlike LTI models which bleed information across boundaries. (p.8, §3.5) ^mamba-33
- The parameter Δ (timestep) is the most important selective parameter. Large Δ → ∞ causes the model to focus on the current input and reset state (like a gate); small Δ → 0 causes the model to persist state and ignore the input. Δ generalizes the role of RNN gates. (p.8–9, §3.5) ^mamba-34
  > connection: The Δ parameter is playing the same role as the forget gate in LSTMs — controlling how much past state to carry forward. The difference is that in Mamba, Δ is a principled consequence of the discretization of continuous dynamics, not a heuristic addition. (p.8–9, §3.5) ^mamba-35
- **Theorem 1:** When N=1, A=-1, B=1, s_Δ = Linear(x), τ_Δ = softplus, the selective SSM recurrence takes the form of a gated RNN: g_t = σ(Linear(x_t)), h_t = (1 - g_t)·h_{t-1} + g_t·x_t. The authors state that *discretization of SSMs is the principled foundation of heuristic gating mechanisms.* (p.8, §3.5 Theorem 1) ^mamba-36
  > comment: This theorem establishes that RNN gating is a special case of selective SSMs — a unifying result that places SSMs and gated RNNs under a common theory. It upgrades gating from a practical hack to a theoretically grounded mechanism. ^mamba-37
- Selective B and C parameters allow finer-grained control: B controls whether to let an input x_t into the state h_t; C controls whether to let state h_t into the output y_t. Together they allow the model to modulate recurrent dynamics based on content (input) and context (hidden state). (p.9, §3.5) ^mamba-38

## §4.1 Synthetic Tasks (p.9–11)

- On Selective Copying, the S6 (selective SSM) layer alone achieves 97% accuracy vs. 18.3% for S4 without selection, confirming that selectivity is the key differentiator and not architectural gating. Mamba (S6 layer in Mamba architecture) achieves 99.8%. (p.11, §4.1, Table 1) ^mamba-39
- On Induction Heads, Mamba solves the task perfectly and **generalizes to million-length sequences — 4000× longer than training length** — while attention models (MHA) fail to extrapolate beyond 2× training length. This demonstrates that the selective state mechanism can hold relevant information indefinitely without the positional-encoding constraints of attention. (p.10–11, §4.1, Table 2) ^mamba-40
  > comment: The extrapolation result is striking. Attention fails to extrapolate because its positional encodings and relative-position biases are length-dependent. Mamba's selectivity is purely content-based and stateless with respect to position, so it generalizes. This is a fundamental architectural difference, not a fine-tuning artifact. ^mamba-41

## §4.2 Language Modeling (p.11–12)

- Mamba is the first attention-free model to match the performance of a strong Transformer++ baseline (incorporating PaLM/LLaMA improvements: rotary embeddings, SwiGLU MLP, RMSNorm) on scaling laws across model sizes from ~125M to ~1.3B parameters on The Pile dataset. Performance advantage grows with sequence length. (p.11, §4.2, Figure 4) ^mamba-42
- Zero-shot downstream evaluations (Table 3): Mamba is best-in-class at each model size compared to Pythia, RWKV, H3, and Hybrid H3 at sizes 130M–2.8B, generally matching baselines at twice its size. (p.12, §4.2.2, Table 3) ^mamba-43
  > question: The comparison to RWKV and H3 (both attention-free recurrent models) is encouraging, but the comparison to Transformers is evaluated only up to ~1.3B parameters. Whether Mamba maintains its advantage at 7B+ (the range where most frontier open-source models live) is explicitly flagged as a limitation. ^mamba-44

## §4.3 DNA Modeling (p.12–13)

- On genomic sequence pretraining (HG38 human genome), Mamba matches or outperforms Transformer++ and HyenaDNA with 3–4× fewer parameters at fixed sequence length. More importantly, Mamba's pretraining perplexity *improves monotonically with longer context* up to 1M tokens, while HyenaDNA (an LTI model) *degrades* with longer context. (p.12–13, §4.3, Figure 5) ^mamba-45
  > comment: The context-length scaling result for DNA is the empirical validation of the selectivity-as-compression argument from §3.1. LTI models cannot ignore irrelevant context; as context grows, the noise accumulates. Selective models filter and therefore genuinely use longer context. ^mamba-46
- On the species classification task (distinguishing 5 great apes species with 99% shared DNA), Mamba achieves significantly higher accuracy at sequence lengths >64K, where the discriminative signal is spread sparsely across a very long sequence. (p.13, §4.3.3, Figure 6) ^mamba-47

## §4.4 Audio Modeling (p.13–14)

- On audio waveform pretraining (YouTubeMix piano dataset), both Mamba and S4+MLP improve with longer context, but Mamba improves faster and the gap widens at longer sequences. Mamba also outperforms GAN- and diffusion-based audio generation baselines (WaveNet, DiffWave) despite being much smaller, on the SC09 speech generation benchmark. (p.13–14, §4.4) ^mamba-48

## §4.5 Speed and Memory (p.15)

- Mamba's efficient scan is 40× faster than a standard scan implementation in PyTorch for long sequences, and faster than FlashAttention-2 beyond sequence length 2K. Inference throughput is 4–5× higher than Transformers of the same size, because Mamba does not require a KV cache (its state is constant-size O(N) regardless of sequence length). (p.15, §4.5, Figure 8) ^mamba-49
  > comment: The constant-size state at inference is the key architectural difference from attention: KV cache grows linearly with context length, while Mamba's state is bounded by N (state dimension), a constant set at training time. This eliminates the memory bottleneck that limits Transformer batch sizes at inference. ^mamba-50

## §4.6 Ablations (p.15–16)

- Ablation of selective parameters: Δ alone (without selective B or C) already gives most of the performance gain, consistent with its role as the primary gating parameter (Theorem 1). All three selective (Δ, B, C together) gives the best results. (p.16, §4.6, Table 7) ^mamba-51
- Increasing state dimension N dramatically improves performance when B and C are also selective (over 1.0 perplexity improvement for N=1 to N=16 with <1% additional parameters). With constant B and C (LTI), larger N provides little benefit. This confirms that selectivity is what makes a larger state useful. (p.16, §4.6, Table 10) ^mamba-52
  > comment: This is a very clean ablation result: state size only matters when the model can *selectively* decide what to put in the state. A large LTI state is wasteful because it accumulates everything equally; a large selective state can maintain a richer compressed context. (p.16, §4.6) ^mamba-53

## §5 Discussion (p.16–17)

- Limitations: (1) Mamba has only been validated up to ~1.3B parameters; frontier-scale performance vs. Transformers is an open question. (2) SSMs' inductive bias toward continuous-time signals (audio, video) may not transfer as cleanly to discrete modalities at all scales. (3) The rich ecosystem of techniques around Transformers (fine-tuning, RLHF, quantization, prompting, in-context learning) has not been fully ported to SSMs. (p.16–17, §5) ^mamba-54
  > question: The downstream affordances limitation is particularly significant. Transformers' in-context learning ability, which Mamba's Induction Heads result seems to replicate in a narrow sense, may depend on properties of attention (like the key-value memory structure) that SSMs do not share in the same way. Is Mamba's in-context learning mechanism actually the same operation as attention's, or a different computation that produces similar outputs on simple tasks? ^mamba-55

## Appendix A: Selection vs. Gating (p.24)

- The authors carefully distinguish **selection** (input-dependent dynamics along the sequence dimension) from architectural **gating** (elementwise multiplicative interactions within a position, which do not interact along the sequence axis). Gating does not affect the spacing between tokens or alter the hidden state's temporal dynamics. (p.24, App. A) ^mamba-56
  > comment: This distinction is load-bearing for the paper's claims. If gating were equivalent to selection, architectures like H3 would solve the Selective Copying task (they only partially do). The paper argues it is not, with the ablation evidence from Table 1. ^mamba-57

## Appendix B: Related Work (p.24–26)

- Prior SSMs (S4, S5, Hyena, RWKV, RetNet) are all LTI. Mamba is, to the authors' knowledge, the first truly selective SSM that achieves both efficient training and efficient inference on real data modalities. (p.24–25, App. B) ^mamba-58
- Linear attention methods (Katharopoulos et al. 2020, Performer, AFT/RWKV) linearize the attention kernel and thereby obtain a recurrent form, which connects them to SSMs. However, they typically sacrifice model quality for efficiency and do not have principled state-expansion mechanisms. (p.26, App. B.4) ^mamba-59
  > connection: Linear attention occupies a middle ground between attention and SSMs: it approximates attention with a recurrent computation but inherits attention's content-addressing structure in a linearized form. This makes it a hybrid that shares weaknesses of both: worse quality than attention, and no selectivity mechanism like Mamba. ^mamba-60
