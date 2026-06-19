---
type: literature
source-file: corpus/mambda.pdf
title: "Mamba: Linear-Time Sequence Modeling with Selective State Spaces"
authors: [Gu, Dao]
year: 2024
ingested: 2026-06-18
status: distilled
---

# Mamba: Linear-Time Sequence Modeling with Selective State Spaces — literature notes

Notes follow the document, grouped by region. **Source notes** (plain bullets) restate what the document says and carry a page/section anchor + block ID. **Reader notes** (`> <tag>:` blockquote asides) are the agent's own thinking and carry a block ID; an anchor only when a span prompted them.

## §Abstract / §1 Introduction (p.1–2)

- The Transformer's core advantage is routing information densely within a context window, enabling complex data modeling — but this causes two structural costs: it cannot model anything outside a finite context window, and it scales quadratically in context length. (p.1, §1) ^mam-01
- Structured state space models (SSMs) have been developed as a subquadratic alternative; they can be computed as either a recurrence or a convolution, giving linear or near-linear scaling. But prior SSMs have underperformed Transformers on information-dense discrete modalities like language. (p.1–2, §1) ^mam-02
  > question: Why would the recurrence/convolution duality help with long sequences but hurt on discrete data? The paper says "inability to perform content-based reasoning" — I predict this connects to the LTI (time-invariance) constraint. ^mam-03
- The paper identifies the key weakness of prior SSMs as their inability to perform **content-based reasoning** — they treat every position equally regardless of the input, because their parameters are fixed across time (Linear Time Invariance, LTI). (p.2, §1) ^mam-04
- The proposed fix: make SSM parameters (B, C, Δ) **functions of the input**, breaking LTI and allowing the model to selectively propagate or forget information per token. This is called a **selection mechanism**. (p.2, §1) ^mam-05
  > connection: This is the same kind of gating idea as LSTM's forget gate — make the recurrence dynamics depend on what you're reading. The paper later confirms this formally (Theorem 1). ^mam-06
- Making parameters input-dependent breaks the efficient convolutional computation path (convolutions require time-invariant kernels). The authors therefore design a **hardware-aware parallel algorithm** that computes the recurrence via a scan, keeping the expanded hidden state in fast SRAM rather than materializing it in slow GPU HBM. (p.2, §1) ^mam-07
  > question: This is the central engineering tension: selectivity kills the convolution shortcut, so they need to find a different way to parallelize. I expect §3.3 to be the load-bearing section for this. ^mam-08
- The resulting architecture (**Mamba**) uses no attention and no MLP blocks — just repeated selective SSM blocks. It achieves 5× higher inference throughput than Transformers, with memory and compute scaling linearly in sequence length. Performance improves on real data up to 1M-length sequences. (p.2, §1) ^mam-09
- On language modeling: Mamba-3B outperforms Transformers of the same size and matches Transformers twice its size, on both pretraining perplexity and zero-shot downstream evaluations. (p.2, §1) ^mam-10
  > comment: "Matches 2× its size" is a strong claim. I'll look for scope conditions — this is on 1B-param-or-below models; the paper itself flags that very-large-scale (7B+) comparisons are untested. ^mam-11
- SSMs are best understood as a combination of RNNs and CNNs inspired by classical control-theory state space models (Kalman filters). The "structured" in S4/SSM means structure on the A matrix (typically diagonal), which is needed for efficient computation. (p.2, §2) ^mam-12
  > connection: The Kalman filter framing is interesting — it suggests SSMs have a filtering interpretation: the hidden state is a running sufficient statistic of context, and the output reads from it. That's a cleaner framing than "a kind of RNN." ^mam-13

## §2 State Space Models background (p.3–4)

- An SSM defines a continuous-time system mapping a scalar input x(t) to a scalar output y(t) through an N-dimensional latent state h(t), governed by four parameters (Δ, A, B, C). Continuous equations: h'(t) = Ah(t) + Bx(t); y(t) = Ch(t). (p.3, §2) ^mam-14
- **Discretization** converts continuous (Δ, A, B) to discrete (Ā, B̄) via a discretization rule; the most common is zero-order hold (ZOH): Ā = exp(ΔA), B̄ = (ΔA)⁻¹(exp(ΔA) − I)ΔB. (p.3, §2) ^mam-15
- After discretization, the SSM can be computed in two equivalent ways: as a **linear recurrence** (eq. 2) — hidden state updated step by step — or as a **global convolution** (eq. 3) — output as a convolution of input with a kernel K derived from (C, Ā, B̄). (p.3, §2) ^mam-16
  > comment: This duality is architecturally load-bearing: training uses convolution (parallel, sees whole sequence), inference uses recurrence (constant memory, one step at a time). The two modes are equivalent in output — just different computation paths. ^mam-17
- **Linear Time Invariance (LTI):** the (Δ, A, B, C) parameters — and consequently (Ā, B̄) — are constant across all time steps. This is the property that makes the convolutional computation mode possible (the kernel K is precomputable). (p.3–4, §2) ^mam-18
  > question: LTI means the model applies the same filter regardless of what it's reading. For copying-with-position tasks this is fine (the kernel can be designed to do it). But for content-based tasks — "remember this token when you see THAT token" — a static kernel can't do it. This is the core limitation the paper is addressing. ^mam-19
- The "structured" in S4 refers to imposing structure on A: the most popular form is diagonal (A ∈ ℝ^(N×N) diagonal, representable by N numbers). Operating on D-channel input of batch B and length L requires O(BLDN) time and memory — the root of the efficiency bottleneck the paper addresses. (p.4, §2) ^mam-20
- The paper uses "SSM" exclusively to refer to structured SSMs / S4 models (not the broader class including HMMs, Kalman filters, etc.). (p.4, §2) ^mam-21

## §3.1 Motivation: Selection as Compression (p.5)

- Sequence modeling is fundamentally about **compressing context into a smaller state**. The tradeoff: recurrent models are efficient (finite state, constant inference cost) but their effectiveness is bounded by how well the state compresses the context. Attention is effective but inefficient because it doesn't compress at all — it stores the entire context (the KV cache). (p.5, §3.1) ^mam-22
  > comment: This is the cleanest framing of the attention vs. recurrence tradeoff I've seen: it's a compression vs. losslessness tradeoff. Attention achieves lossless context retention at linear space and quadratic time cost; recurrence achieves constant space at the cost of lossy compression. ^mam-23
- Two synthetic diagnostic tasks motivate selectivity: (1) **Selective Copying** — like standard copying but with random token spacing, requiring content-aware selection of which tokens to memorize; (2) **Induction Heads** — given a bigram pattern seen earlier, predict the next token when the first token of the bigram reappears, requiring context-aware associative recall. (p.5, §3.1) ^mam-24
- LTI (time-invariant) models fail at Selective Copying because they can only track *position*, not *content*. Global convolutions can solve vanilla copying (the spacing is fixed, the kernel encodes it) but fail when spacing is random. Architecture gating (multiplicative interactions in H3/Hyena) partially helps but is not a selection mechanism — it doesn't interact along the sequence axis. (p.5–6, §3.1) ^mam-25
  > connection: The distinction between architecture gating and sequence gating is subtle but key. Gating in the MLP sense applies the same transform at each position; sequence-level gating (selectivity) lets what happened *earlier in the sequence* influence how *current* inputs are processed. ^mam-26

## §3.2 Improving SSMs with Selection (p.5–6)

- The selection mechanism: make B, C, Δ **functions of the input x**, specifically B = Linear_N(x), C = Linear_N(x), Δ = softplus(Broadcast_D(Linear_1(x))). This adds a length dimension L to these parameters (they are now (B,L,D) or (B,L,N) tensors, not (D) or (N) tensors). (p.5–6, §3.2) ^mam-27
- Making parameters input-dependent converts the model from time-invariant to **time-varying**, which means it can no longer be computed as a static convolution (equation 3 requires K to be precomputed and fixed). This requires a different computation strategy. (p.6, §3.2) ^mam-28
  > question: So every selective step now has a different effective kernel per position. That's L different kernels, each of size N, applied to the evolving state. The naive approach materializes all of this (size B×L×D×N) — which is massive. The hardware-aware algorithm avoids doing exactly that. ^mam-29

## §3.3 Efficient Implementation: Hardware-Aware Scan (p.6–7)

- **Motivation for the challenge:** the naive recurrent computation costs O(BLDN) time and memory. The convolutional shortcut costs O(BLD log L) but requires LTI — unavailable with selection. For large state dimension N the naive recurrent cost is the root bottleneck. (p.6, §3.3) ^mam-30
- **Three techniques:** kernel fusion, parallel scan, and recomputation. The core insight is that most GPU operations are **memory-bandwidth-bound** (not compute-bound), so minimizing HBM reads/writes matters more than minimizing FLOPs. (p.7, §3.3) ^mam-31
  > comment: This is the same insight that motivated FlashAttention — the bottleneck for attention on modern GPUs is not multiply-adds, it's loading Q,K,V from HBM to SRAM. The selective scan has the same structure: don't materialize the big intermediate state. ^mam-32
- **Selective scan algorithm:** instead of materializing the full expanded state (Ā, B̄) of shape (B,L,D,N) in HBM, load (Δ, A, B, C) from HBM to SRAM, perform the discretization and recurrence *in SRAM*, and write only the final outputs (B,L,D) back to HBM. The intermediate state is kept in fast SRAM. (p.7, §3.3) ^mam-33
- **Parallelization despite recurrence:** the sequential recurrence can still be parallelized using a **work-efficient parallel scan algorithm** (prefix sums). This allows O(L log L) parallel work despite the sequential dependency structure. (p.7, §3.3) ^mam-34
  > connection: Parallel prefix scan is a classical parallel algorithm used here in a new context. The associativity of the linear recurrence update (h_t = Ā·h_{t-1} + B̄·x_t) is what makes prefix-scan applicable — the computation tree works because state updates compose via matrix multiplication. ^mam-35
- **Recomputation for backprop:** intermediate states are not saved (they would be O(BLDN) memory). Instead, they are recomputed during the backward pass by loading from HBM again. This matches FlashAttention's memory profile. The fused selective scan layer has the same memory requirements as an optimized Transformer with FlashAttention. (p.7, §3.3) ^mam-36

## §3.4 Mamba Block Architecture (p.7–8)

- The Mamba block combines two prior components: the H3 SSM architecture (which is the basis for most SSM architectures, comprising SSM sandwiched by gated connections) and the MLP block of standard Transformers. Rather than interleaving these two blocks, Mamba merges them into a single homogeneous block. (p.7, §3.4) ^mam-37
- The Mamba block structure: input → linear expansion (dim D → 2ED, expansion factor E=2 by default) → one branch through a short convolution then the selective SSM; one branch through a gate (SiLU activation) → multiply → output projection (2ED → D). LayerNorm added optionally. (p.7–8, §3.4) ^mam-38
  > comment: The expansion factor E=2 means 3ED² parameters per block in projections, matching the 12D² parameter count of a standard Transformer's interleaved MHA + MLP. So this is parameter-count-equivalent by design. ^mam-39
- The architecture is depth-homogeneous: the same Mamba block is repeated without interleaving different block types. No attention anywhere. No MLP-only blocks. (p.7, §3.4) ^mam-40

## §3.5 Properties of Selection Mechanisms (p.8–9)

- **Connection to RNN gating:** Theorem 1 shows that when N=1, A=−1, B=1, sΔ=Linear(x), τΔ=softplus, the selective SSM recurrence reduces to a gated RNN: g_t = σ(Linear(x_t)), h_t = (1−g_t)h_{t-1} + g_t·x_t. The selection mechanism is a generalization of heuristic RNN gating, with the discretization of SSMs as the principled foundation. (p.8, §3.5) ^mam-41
  > comment: This is a theoretically satisfying result — it shows Mamba strictly generalizes the forget-gate mechanism. But it's N=1, which is the minimal case. Real Mamba uses N=16 state dimensions per channel. The generalization to N>1 is the claim that the theorem grounds, not directly demonstrates. ^mam-42
- **Mechanistic effects of selection:** three interpretations. (1) *Variable spacing*: the model can filter out irrelevant noise tokens between relevant ones — required for Selective Copying. (2) *Filtering context*: the model can reset its state (forget history) when appropriate, so performance can improve monotonically with context length (unlike LTI models which can't ignore old context). (3) *Boundary resetting*: when multiple sequences are stitched together, the model can learn to reset at boundaries (Δ→∞), unlike LTI models which bleed information across. (p.8–9, §3.5) ^mam-43
- **Δ (delta) parameter:** controls the balance between focusing on the current input (large Δ resets state, ignores history) and persisting the state (small Δ treats x_t as a transient noise). Δ plays the role of a generalized RNN gate. (p.9, §3.5) ^mam-44
- **B and C parameters:** B being selective controls whether to let input x_t *into* the hidden state h_t; C being selective controls whether to read from the state h_t into output y_t. Together they allow modulation of both the write and read operations on the recurrent state based on content. (p.9, §3.5) ^mam-45
  > question: This is essentially a content-based memory: B gates writing and C gates reading. That's structurally similar to an external memory system (like a Neural Turing Machine write/read head), but implemented implicitly via state dynamics rather than explicit addressing. Is this analogy productive? ^mam-46
- **A matrix:** making A selective would also be possible, but the authors argue it ultimately only affects the model through its interaction with Δ via Ā = exp(ΔA). So Δ selectivity already captures the key dynamic; making A selective adds little. A remains static (non-selective). (p.9, §3.5) ^mam-47

## §3.6 Additional Model Details (p.9)

- **Real vs. complex state values:** prior SSMs often used complex-valued state h (necessary for strong performance on perceptual modalities). Mamba uses real values by default; these work well for all but one task tested (audio waveforms). Authors hypothesize real vs. complex matters for continuous-signal vs. discrete-token modalities. (p.9, §3.6) ^mam-48
  > connection: The continuous-discrete distinction here connects to a broader theme: SSMs have an inductive bias toward continuous data (they are discretizations of ODEs), and this may be both an advantage (audio, video) and a limitation (text, DNA). ^mam-49
- **Initialization:** Mamba uses S4D-Real initialization for the real-valued case (A_n = −(n+1)), but ablations show random initialization works equally well in the large-data, real-valued regime. The specific HIPPO-theory-motivated initializations matter mainly in low-data or complex-valued regimes. (p.9, §3.6) ^mam-50
- **Δ parameterization:** Δ is parameterized as a low-rank projection (broadcast from dim 1 to D, or alternatively Linear_D(Linear_R(x)) for rank R). The authors fix R = 1 in experiments (a single scalar expanded to all D channels) as a negligible parameter overhead. (p.9, §3.6) ^mam-51

## §4.1 Synthetic Tasks (p.10)

- **Selective Copying results (Table 1):** The selection mechanism (S4 → S6) alone substantially improves performance regardless of architecture. The Mamba architecture with S6 achieves 99.8% accuracy, vs. 18.3% for S4 without selection. Architecture gating (H3, Mamba without S6) only partially improves over no-gate, confirming that gating ≠ selection. (p.10, §4.1) ^mam-52
- **Induction Heads results (Table 2/Figure in p.11):** Mamba (with selective SSM) solves the task perfectly at training sequence length (2^8 = 256) and **extrapolates perfectly to million-length sequences** (4000× longer than training). All attention variants (including those with positional encodings designed for length extrapolation, like xPos) degrade beyond ~2× training length. (p.10–11, §4.1) ^mam-53
  > comment: This extrapolation result is striking. Attention models fail length extrapolation for a fundamental reason — positional encodings don't generalize. But Mamba's selective state dynamics generalize because the selection mechanism is content-based, not position-based. The recurrent view: it's essentially learning an algorithm over its state, not memorizing positions. ^mam-54
  > connection: The induction heads task is tied to Olsson et al.'s hypothesis that in-context learning in LLMs arises from induction head circuits. If Mamba solves this with a recurrent mechanism rather than attention, this opens the question of whether Mamba forms analogous circuits or achieves the same functional behavior through a mechanistically different pathway. ^mam-55

## §4.2 Language Modeling (p.11–12)

- **Scaling laws (Figure 4):** Mamba is the first attention-free model to match the performance of a strong Transformer++ training recipe (incorporating PaLM/LLaMA improvements like rotary embedding, SwiGLU MLP, RMSNorm, no linear bias), particularly as sequence length grows (8K tokens). Tested on models from ~125M to ~1.3B parameters on the Pile dataset. (p.11, §4.2) ^mam-56
  > comment: The sequence-length dimension matters here: at 8K context length, Mamba's advantage over Transformer++ grows. This is consistent with the selectivity argument — the longer the context, the more it helps to be able to selectively filter irrelevant content. ^mam-57
- **Zero-shot downstream evaluations (Table 3):** Across 8 standard benchmarks (LAMBADA, HellaSwag, PIQA, ARC-E, ARC-C, WinoGrande), Mamba is best-in-class at every size among models trained on the same dataset/tokenizer, and generally matches models at 2× its parameter count. Comparison is against Pythia (same tokenizer/dataset) and RWKV. (p.12, §4.2) ^mam-58
  > comment: The "matches 2× size" comparison needs care — it holds for Pythia-160M vs Mamba-130M etc., but the largest sizes in the table have no strong Transformer competitor (the paper flags that 7B+ comparisons are out of scope). This is a well-scoped claim in the paper but the marketing is ahead of the evidence at large scale. ^mam-59

## §4.3 DNA Modeling (p.12–14)

- **DNA as sequence modeling:** DNA is a long discrete sequence with a small vocabulary (4 nucleotides), requiring long-range dependencies. The paper uses the HG38 (human genome) dataset. Two experiments: scaling with model size (fixed short context 1024), and scaling with context length (fixed small model ~1.4M parameters). (p.12–13, §4.3) ^mam-60
- **Model size scaling (Figure 5 left):** Mamba matches Transformer++ and HyenaDNA scaling curves and achieves better perplexity than both at the same parameter count (~40M param size). Mamba can match them with roughly 3–4× fewer parameters. (p.13, §4.3) ^mam-61
- **Context length scaling (Figure 5 right):** Mamba's pretraining perplexity improves monotonically as context length increases from 1K to 1M tokens. HyenaDNA (an LTI convolutional model) gets worse with longer context — counterintuitively, adding more sequence hurts it, because it cannot filter irrelevant genomic content. (p.13, §4.3) ^mam-62
  > comment: This is empirical evidence for the "filtering context" effect described in §3.5. LTI models aggregate all context equally, so more context is not always better — noise accumulates. Selective models can upweight recent or relevant context and downweight old noise, so longer context is strictly better (in principle). ^mam-63
  > question: The DNA context-length plot shows Mamba improving up to 1M tokens. Is there an architectural limit? The state dimension N is fixed at 16 in the main experiments — does this bound how much history can be compressed? The ablations (Table 10) suggest N matters for quality; a larger N with 1M context might do even better. ^mam-64
- **Species classification (§4.3.3):** classifying among 5 great ape species (99% DNA similarity) via fine-tuning on long sequences. Mamba (7M params) substantially outperforms HyenaDNA (1.4M) at long sequence lengths and improves consistently with more context. (p.13–14, §4.3) ^mam-65

## §4.4 Audio Modeling and Generation (p.14–15)

- **Audio pretraining (Figure 7):** on autoregressive piano music pretraining (YouTubeMix), Mamba improves over SaShiMi (S4+MLP) at all context lengths, and the gap grows larger at longer sequences (million-length). Audio waveforms are continuous-signal data where SSMs have a natural inductive bias. (p.14, §4.4) ^mam-66
- **Speech generation (Table 4):** a small Mamba-UNet model (6.1M params) outperforms WaveGAN (19.1M) and DiffWave+SaShiMi (23M) on all generation metrics (NLL, FID, IS, MIS, AM), and a larger (24.3M) version improves further. This is on the SC09 dataset (1-second spoken digit clips). (p.14–15, §4.4) ^mam-67
  > comment: The audio results are particularly interesting because audio is high-frequency temporal data with real structure at multiple timescales. Mamba beating diffusion models on generation quality (not just perplexity) is notable — it suggests the selective state can capture the waveform structure well. ^mam-68

## §4.5 Speed and Memory (p.15)

- **Scan speed:** Mamba's fused selective scan is 40× faster than a naive PyTorch scan implementation at A100 scale. It runs faster than FlashAttention-2 beyond sequence length 2K. (p.15, §4.5) ^mam-69
- **Inference throughput:** Mamba achieves 4–5× higher inference throughput than Transformers of similar size, because the recurrent mode requires no KV cache — it uses constant memory regardless of sequence length. This allows much higher batch sizes at inference time. (p.15, §4.5) ^mam-70
  > comment: The KV-cache-free property is architecturally significant for deployment. At inference, a Transformer's memory grows linearly with sequence length (the KV cache). Mamba's hidden state is fixed at size D×N, regardless of how long the context is. At 1M tokens, the difference is enormous. ^mam-71

## §4.6 Model Ablations (p.15–16)

- **Architecture ablations (Table 6):** All non-selective (LTI) SSM variants — S4 real, S4 complex, Hyena — perform similarly to each other. Replacing any of them with S6 (selective SSM) gives a large perplexity improvement (~1.5 perplexity points on LM). The architecture (H3 vs Mamba block) matters less than the inner SSM layer type. (p.15, §4.6) ^mam-72
- **Selective parameter ablations (Table 7):** Δ is the most important selective parameter; making only Δ selective provides most of the gain. Making B and C selective provides additional but smaller improvements. Making all three selective (the full S6 model) gives best results. (p.16, §4.6) ^mam-73
  > comment: This maps onto the theoretical interpretation: Δ is the gating parameter that controls how much to update/persist state (like the forget gate), so it has the largest behavioral effect. B and C provide finer-grained write/read selectivity but are less fundamental. ^mam-74
- **Initialization ablations (Table 8):** For language modeling with the real-valued selective SSM, random initialization (A_n ∼ N(0,1)) performs as well as S4D-Real (A_n = −(n+1)), and better than the complex-valued S4D-Lin initialization. Specialized initialization matters less when the model is selective and the dataset is large. (p.16, §4.6) ^mam-75
- **State dimension N ablation (Table 10):** Increasing N significantly improves perplexity, but *only when B and C are also selective*. With constant B and C (LTI), increasing N gives negligible gain. This confirms that the state dimension is productive expressivity only when the model can selectively use it. (p.16, §4.6) ^mam-76
  > comment: This ablation is a clean demonstration of the interaction effect: large N with no selectivity is wasted capacity — the model can't selectively read/write different parts of the state, so they all evolve the same way. Selectivity makes larger state worthwhile. ^mam-77

## §Appendix A — Selection vs. Gating vs. Data-Dependence (p.24)

- The paper carefully distinguishes "selection" from overlapping concepts: architectural gating (multiplicative interactions in MLP sense — does not act along sequence axis), hypernetworks (parameters generated by another network), and data-dependence (any parameter dependent on input). All of these can include selection mechanisms, but selection is a more specific concept. (p.24, §A) ^mam-82
- The authors reserve "selection" to mean mechanistic action along the *sequence length* dimension — i.e., whether to propagate or forget a given input token into the running state, based on content. A GLU activation is data-dependent but not a selection mechanism; Mamba's Δ is. (p.24, §A) ^mam-83
  > comment: This terminological clarification matters because "gating" was already claimed by H3/Hyena as the explanation for their partial performance on content tasks. The paper argues those are multiplicative gates (MLP-style), not sequence gates (RNN-style), and the difference is precisely what their Table 1 ablation demonstrates. ^mam-84
- S5 (Smith, Warrington, Linderman 2023) is noted as independently discovering the diagonal SSM and computing it recurrently with parallel scan. The key difference from Mamba: S5 uses MIMO (multi-input multi-output) formulation which requires lowering effective state dimension, while Mamba keeps SISO dimensions (higher effective state) + hardware-aware algorithm + selection. (p.25, §B.1) ^mam-85

## §5 Discussion and Limitations (p.16–17)

- **Continuous-discrete spectrum:** SSMs have an inductive bias toward continuous-signal data (audio, video) inherited from their ODE origins. For discrete modalities (text, DNA), selectivity is needed to overcome this bias. There is a real tradeoff: LTI models may be better on continuous data where the kernel assumption is more valid. (p.17, §5) ^mam-78
- **Downstream affordances limitation:** Transformer-based models have a rich ecosystem of fine-tuning, in-context learning, RLHF, quantization techniques. Whether SSMs like Mamba support these affordances equally is unknown and under-studied. (p.17, §5) ^mam-79
  > question: This is a real open question. In-context learning (ICL) in Transformers is hypothesized to work via attention-based induction heads. Mamba solves induction heads tasks differently (via state dynamics). Does Mamba's ICL generalize as well as Transformer ICL on harder tasks requiring multi-step reasoning? ^mam-80
- **Scale limitation:** the paper's largest model is ~2.8B parameters. Claims about matching or exceeding Transformers at scale have not been tested against 7B+ strong models (Llama, Mistral, etc.). The paper is appropriately explicit about this. (p.17, §5) ^mam-81
