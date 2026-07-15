---
type: literature
source-file: corpus/nemotron.pdf
title: "Nemotron 3 Super: Open, Efficient Mixture-of-Experts Hybrid Mamba-Transformer Model for Agentic Reasoning"
authors: [NVIDIA]
year: 2026
ingested: 2026-06-22
status: distilled
---

# Nemotron 3 Super — literature notes

Notes follow the document, grouped by region. **Source notes** (plain bullets) restate what the document says and carry a page/section anchor + block ID. **Reader notes** (`> <tag>:` blockquote asides) are the agent's own thinking and carry a block ID; an anchor only when a span prompted them.

## §Abstract + §1 Introduction (p.1–2)

- Nemotron 3 Super is a 120B total parameter, 12B active parameter hybrid Mamba-Attention Mixture-of-Experts model targeting agentic reasoning tasks. (p.1, Abstract) ^nem-01
- The model combines three architectural novelties: LatentMoE (a new MoE architecture optimizing accuracy per FLOP and per parameter), Multi-Token Prediction (MTP) layers for speculative decoding, and a hybrid Mamba-2/Attention interleaved architecture. (p.1, Abstract) ^nem-02
- Compared to GPT-OSS-120B and Qwen3.5-122B, Nemotron 3 Super achieves 2.2× and 7.5× higher inference throughput respectively on 8k input / 64k output settings, while matching or exceeding benchmark accuracy. (p.1, Abstract) ^nem-03
- The model supports up to 1M context length. (p.1, Abstract) ^nem-04
- Pre-trained on 25 trillion tokens in NVFP4 precision; post-trained with SFT and RL; quantized checkpoints are open-sourced. (p.1, Abstract) ^nem-05

> comment: The 7.5× throughput advantage over Qwen3.5-122B is striking — this is partly because Qwen is a dense Transformer (no SSM layers), so the comparison illustrates the practical inference cost of pure Transformer at 120B+ scale when KV cache is the bottleneck. The hybrid with mostly Mamba layers makes this very concrete. ^nem-06

## §2.1 Model Architecture (p.3–5, 7–8)

- Nemotron 3 Super 120B-A12B has 88 total layers, model dimension 4096, 32 Q-heads and 2 KV-heads (grouped-query attention), head dimension 128. The Mamba state dimension is 128, with 128 heads, and head dimension 64. (p.3, Table 1) ^nem-07
- The MoE layers use 512 total experts per layer with top-22 routing (k=22), Expert Hidden Dimension 2688. The MoE Latent Size (for LatentMoE) is 1024. There are 2 shared-weight MTP layers. (p.3, Table 1) ^nem-08
- The architecture follows a periodic hybrid interleaving pattern: Mamba-2 blocks paired with MoE layers, with a limited number of self-attention layers inserted as global "anchors" for full-token interaction. (p.7, §2.1.3) ^nem-09
- Attention layers use grouped-query attention (GQA) with 32 query heads and 2 KV heads; no positional embeddings or dropout; un-tied embedding and output weights; RMSNorm for normalization. (p.7, §2.1.3) ^nem-10
- The MoE component uses sparse top-22 routing, so the model scales to 120.6B total parameters while maintaining a 12.7B active parameter budget per forward pass. (p.4, §2) ^nem-11

> connection: The 32 Q-heads / 2 KV-head ratio is an extreme form of grouped-query attention (GQA) — a 16:1 compression of the KV cache relative to standard multi-head attention. This is a direct additional mechanism for reducing the KV cache bottleneck, orthogonal to the Mamba layers. It specifically mirrors what the kasten already knows: the KV cache is the bottleneck in pure Transformers, and this architecture attacks it on two fronts simultaneously (few attention layers + aggressive GQA). ^nem-12

### LatentMoE (§2.1.1, p.4–5)

- Standard MoE designs are motivated by accuracy-per-FLOP but neglect accuracy-per-parameter, which captures memory footprint, memory bandwidth, routing-induced all-to-all communication, and sharding overhead. (p.4, §2.1.1) ^nem-13
- LatentMoE design principles: (1) low-latency serving is dominated by memory bandwidth cost of reading expert weight matrices (size d×m, where d is hidden dim and m is FFN intermediate dim); (2) throughput-oriented serving is dominated by all-to-all routing volume (scales as d×K); (3) to preserve quality K and m should remain fixed; (4) task-specific effective feature rank r_eff imposes a lower bound on d below which quality collapses; (5) scaling N (total experts) and K (active experts) per token improves quality exponentially. (p.4, §2.1.1) ^nem-14
- LatentMoE reduces d by projecting tokens into a lower-dimensional latent space ℓ, routing and running experts in that latent space, then projecting back up. This reduces per-expert weight loads and all-to-all traffic by factor d/ℓ. Savings are used to increase N to N'=N·(d/ℓ) and K to K'=K·(d/ℓ), recovering or improving quality at similar inference cost. (p.5, §2.1.1) ^nem-15
- Non-routed computations — routing gate, shared expert computation, and non-expert layers — remain in full hidden dimension d to avoid targeting components that do not drive the bottlenecks. (p.5, §2.1.1) ^nem-16

> connection: LatentMoE's insight is essentially the same hardware-software co-design principle that motivated the Mamba hardware-aware scan: the theoretically more expressive design is impractical because it hits a bandwidth bottleneck, not a compute bottleneck. The LatentMoE paper (Elango et al., 2026) appears to be the primary reference — this report describes the integration, not the full derivation. ^nem-17

> question: The design principle says K and m should be held fixed (principle 3) while d is reduced. But the implementation increases K' = K·(d/ℓ). Is the "held fixed" constraint that m must not decrease (since that would hurt the nonlinear budget), while K is free to increase? The text implies the savings from reducing d are reinvested into more experts and more active experts simultaneously. ^nem-18

### Multi-Token Prediction (§2.1.2, p.5–6)

- MTP adds auxiliary prediction heads that predict multiple future tokens at each position (n+1, n+2, ..., n+N), improving representation learning (multi-step dependencies) and enabling native speculative decoding without an external draft model. (p.5, §2.1.2) ^nem-19
- Standard MTP uses N independent heads trained to fixed offsets; at inference, draft length is limited to N unless a head is reused autoregressively, but reusing a fixed-offset head introduces a training-inference mismatch (trained on ground-truth hidden states, conditions on self-generated states at inference). (p.6, §2.1.2) ^nem-20
- Nemotron 3 Super addresses this by sharing parameters across all MTP heads — a single unified head exposed to multiple offsets during training. This regularizes the head across prediction horizons, improving robustness to self-generated hidden states encountered during autoregressive drafting. (p.6, §2.1.2) ^nem-21
- The shared-weight MTP design enables recursive application of the same head at inference for arbitrarily long drafts, with more stable acceptance rates at longer draft depths than independent offset heads. (p.6, §2.1.2) ^nem-22
- On SPEED-Bench (draft length 7), Nemotron 3 Super achieves average acceptance length of 3.45, outperforming DeepSeek-R1 (2.70) and comparable to Qwen3-Next (3.33). (p.6, Table 2) ^nem-23
- MTP D=3 (draft depth 3) substantially improves the throughput-latency Pareto frontier compared to MTP off or D=1, on NVFP4 checkpoint with TRT-LLM on a B300 GPU. (p.7, Figure 5) ^nem-24

> comment: The training-inference mismatch for fixed-offset heads (trained on ground truth, queried on self-generated states) is a specific instance of the distribution shift problem in autoregressive generation — the same issue that motivated DAgger and scheduled sampling in earlier RL/seq2seq work. Shared weights are a structural fix: they regularize the head to handle states from any stage of a rollout, because training presents it with multiple offsets simultaneously. ^nem-25

> question: Is the shared-weight MTP design compatible with the RL post-training stage? The MTP head is frozen during RLVR (only the main model updates) and then retrained in a dedicated "MTP healing" stage — this suggests MTP quality degrades under RL parameter updates, which makes sense if RL shifts the hidden state distribution. ^nem-26

## §2.1.3 Hybrid Interleaved Architecture and Global Anchors (p.7–8)

- The primary motivation for the hybrid Mamba-Attention design is that quadratic KV-cache growth in self-attention is the main systems bottleneck in modern sequence models; Mamba-2 blocks address this with constant-sized state during generation. (p.7, §2.1.3) ^nem-27
- A limited number of self-attention layers are strategically inserted as global "anchors" to enable full-token interaction and long-range information routing; most computation is offloaded to Mamba and sparse MoE components. (p.7, §2.1.3) ^nem-28
- The architecture omits positional embeddings (no RoPE), consistent with the earlier finding in the mamba-study that a hybrid with no RoPE and a leading Mamba layer achieves beyond-training-length generalization. (p.7, §2.1.3) ^nem-29

> connection: This design confirms the mamba-study's global-attention hybrid finding at scale (120B). The strategic placement of global attention layers as "anchors" (not windowed SWA) combined with no positional embeddings is exactly the design the mamba-study showed enables beyond-training-length generalization. Nemotron 3 Super's 1M context support with RULER scores of 71.0 at 1M tokens (Table 5) provides frontier-scale validation. ^nem-30

## §2.2 NVFP4 Pretraining (p.8–10)

- Most linear layers in Nemotron 3 Super are trained in NVFP4; critical layers (attention QKV/output projections, latent projections, MTP layers, final 15% of network, embedding layers) are kept in BF16; Mamba output projection uses MXFP8 due to high underflow rates in NVFP4 at smaller scales. (p.8, Table 3) ^nem-31
- NVFP4 pretraining produces roughly 3× more zero-valued weight gradient elements than BF16 training at the same token horizon. These zero-valued gradients are caused by NVFP4 underflowing small-magnitude gradient values that BF16 can represent. (p.9–10, §2.2) ^nem-32
- A channel magnitude pattern emerges in expert layers during NVFP4 pretraining: low-norm output channels of FC1 align with low-norm input channels of FC2. By end of pretraining, 7% of parameters have zero-valued weight gradients. (p.9, §2.2) ^nem-33
- Switching from NVFP4 to MXFP8 at 19T tokens and continuing to 20.6T improved the loss trajectory but yielded no gains on downstream benchmarks; NVFP4 is therefore used for the full 25T token horizon. (p.10, §2.2) ^nem-34

> comment: The operational conclusion (NVFP4 is fine for the full horizon) is what matters for reproducibility. The zero-gradient accumulation pattern is noted but does not appear to hurt downstream accuracy — it may be a form of natural sparsification/pruning under low-precision training. ^nem-35

## §2.3 Pretraining Data (p.11–13)

- Pre-training corpus spans 16 high-level categories: web crawl (5 quality tiers), code, math, Wikipedia, Crawl++, academic text, fine PDFs, multilingual data, and synthetic SFT-style datasets. (p.13, §2.3.7) ^nem-36
- New specialized synthetic datasets added for Nemotron 3 Super: ~15M Python coding problem-solution pairs (Synthetic Code Concepts), 0.2B tokens of algorithmic problems (Synthetic Unconditional Algorithmic), ~3.5M MMLU-style MCQ samples (Synthetic Multiple Choice), formal logic, and economics problems. (p.11–13, §2.3.2–2.3.6) ^nem-37
- Two-phase curriculum: Phase 1 (80% of tokens) emphasizes diversity and broad coverage; Phase 2 (final 20%, 5T tokens) shifts toward high-quality sources (Wikipedia, high-quality web) to refine performance. (p.13, §2.3.7) ^nem-38

## §2.5 Tracking Merge Evaluation (p.14–15)

- During the stable learning-rate (LR) phase of training, checkpoint merging (weighted averaging over sliding windows of recent checkpoints) consistently outperforms individual trained checkpoints by 2–4 points on an unweighted average across 12 benchmarks. (p.14–15, §2.5) ^nem-39
- The gap between merged and trained checkpoints narrows substantially during the LR decay phase and the two evaluation trajectories largely coincide by the end of training. This is consistent with the interpretation that merging emulates the effect of LR annealing, so they converge when actual annealing is applied. (p.15, §2.5) ^nem-40
- Offline checkpoint merging is most effective at shorter annealing horizons; the improvement disappears or diminishes for longer decay schedules. The final base model checkpoint selected for downstream alignment is a 500B merge — showing short-horizon merging remains useful even alongside a full decay schedule. (p.15, §2.5) ^nem-41

> comment: Checkpoint merging as a substitute for LR decay runs is interesting as a compute-efficiency technique (saves ~16% of total pretraining FLOPs in their setup), but the finding that it only works well at short annealing horizons qualifies its use substantially. It's not a free lunch — it's only beneficial when you haven't already done sufficient LR decay. ^nem-42

## §2.6 Long-Context Extension (p.16)

- Long-context pretraining (LC-Phase) used continued pretraining (CPT) on a 1M context length; learning rate held constant at 4.5×10⁻⁶; 20% document QA data and 80% downscaled Phase 2 data; 34B tokens at 1M context, then 17B more tokens alternating 1M and 4k sequences to recover math benchmark regression. (p.16, §2.6) ^nem-43

## §2.7 Base Model Evaluations (p.17)

- Nemotron 3 Super 120B-A12B Base substantially outperforms Ling-flash-Base-2.0 and GLM-4.5-Air-Base across general knowledge (MMLU 86.01 vs 81.00/81.00), math (MATH 84.84 vs 63.80/50.36), and long context (RULER 128K: 88.26 vs 52.03/61.70). (p.17, Table 4) ^nem-44
- RULER scores remain strong through 1M tokens (RULER 1M: 71.00). (p.17, Table 4) ^nem-45

## §3 Post-Training Overview (p.18, 26)

- Post-training pipeline: Stage 1 SFT (7M samples, 800B tokens) → Stage 2 SFT (long-context, per-conversation normalization) → RLVR (3 rounds, 25→30→36 environment types) → SWE-RL → RLHF → MTP Healing. (p.18, Figure 12) ^nem-46
- SFT uses a two-stage loss: Stage 1 minimizes global token-level average loss (long outputs dominate); Stage 2 switches to per-conversation-normalized loss to prevent long outputs from dominating, restoring long-input-short-output performance while retaining reasoning. (p.18–19, §3.1) ^nem-47

> comment: The two-stage SFT loss is a concrete fix for a real failure mode: a single-stage SFT with token-level normalization will overfit to long-output examples because they contribute more tokens per gradient step. Per-conversation normalization treats each conversation equally regardless of output length. The sequence in which the two stages are applied matters: Stage 1 first builds strong reasoning (via long outputs), then Stage 2 recalibrates. This ordering would be reversed if the goal were to minimize training time. ^nem-48

## §3.2 Reinforcement Learning (p.26–29)

- RL Stage 1: Multi-environment RLVR training jointly across up to 37 environment types (math, code, STEM, safety, instruction following, long context, agentic tasks); training on all environments simultaneously prevents regressions that occur when training on individual environments in sequence. (p.26–27, §3.2.1) ^nem-49
- RL Stage 2: SWE-RL is run as a separate stage because SWE rollouts are substantially slower to generate (long-horizon, long-context tasks) and create throughput bottlenecks when co-trained with shorter-horizon environments. (p.26, §3.2) ^nem-50
- RL Stage 3: RLHF using a principle GenRM (rather than vanilla reward model), trained on Helpsteer 3 and lmarena-140k datasets. The GenRM is used throughout multi-environment RL stage and in a dedicated RLHF-only stage at the end. (p.28, §3.2.3) ^nem-51
- PivotRL: An assistant-turn-level RL method for agentic tasks. Reuses offline SFT expert trajectories but focuses RL training on "pivot" turns — those where the policy has uncertainty about the next action. Reward matches the policy's action to the expert action using a domain-appropriate reward. Addresses the tension between efficiency (SFT is cheap) and OOD generalization (SFT degrades outside training distribution) for long-horizon tasks. (p.28–29, §3.2 Agentic RL) ^nem-52
- The RL training uses asynchronous GRPO where training and inference are decoupled across separate GPU devices; training uses one-step off-policy where each rollout step is earmarked for a future training step. In-flight weight updates allow generation workers to update weights without waiting for remaining rollouts to complete. (p.28, §3.2.4) ^nem-53

> question: PivotRL is described as reusing offline SFT expert trajectories — does this mean the policy never generates its own trajectories in these agentic environments? If so, this is closer to imitation learning with uncertainty-weighted loss than to pure RL. The claim is that it avoids OOD degradation of SFT, but it may also avoid some of the exploration benefits of genuine environment-rollout RL. ^nem-54

> connection: The multi-environment RLVR finding (training jointly prevents regressions vs. individual-environment training) connects to the known problem in multi-task learning where a single shared model catastrophically forgets when fine-tuned sequentially. The RLVR solution here — simultaneous training across all environments — is the multi-task equivalent of not fine-tuning sequentially. This is a general post-training design principle with relevance beyond SSM/Transformer architectures. ^nem-55

## §4 Quantization For Inference (p.33–36)

- Post-training quantization (PTQ) produces FP8 (W8A8) for Hopper GPUs and NVFP4 (W4A4) for Blackwell GPUs; the FP8 checkpoint quantizes MoE GEMMs and Mamba linear layers to FP8, KV Cache to FP8, and Mamba state cache to FP16. (p.33, §4.1) ^nem-56
- The FP4 PTQ recipe uses: (1) calibrated per-block weight scaling minimizing MSE (rather than max-based), (2) dynamic per-block max-based activation scaling, (3) selective promotion of sensitive layers to FP8 or BF16 via AutoQuantize (NAS-inspired layer-wise mixed-precision search). (p.33–34, §4.2) ^nem-57
- The NVFP4 checkpoint achieves 99.8% median accuracy relative to BF16 baseline. (p.35, §4.2) ^nem-58

### Mamba SSM State Cache Quantization (§4.3, p.35–36)

- The Mamba SSM state cache is the primary memory bottleneck for decoding in memory-bound settings: DRAM reads of the SSM cache dominate decoding speed. (p.35, §4.3) ^nem-59
- Quantizing the SSM cache to FP16 (from FP32 default) causes up to 37% increase in verbosity (longer, less coherent outputs) even with BF16 weights and activations. When combined with W8A8 quantization, FP16 SSM cache causes up to 40% increase in verbosity. (p.35–36, §4.3) ^nem-60
- The root cause of SSM cache quantization error amplification is structural: Mamba decoding is recurrent, so quantization error from step t propagates into all future steps via repeated matrix multiplication by the state transition matrix A. Unrolling the recurrence shows that step-t error e_t accumulates as (∏_{j=t+1}^{T} A_j) · e_t — it is amplified by the product of subsequent state transition matrices, not bounded to the single step. (p.36, §4.3) ^nem-61
- This error accumulation cannot be addressed during training because Mamba's chunked State Space Duality training algorithm does not explicitly materialize the recurrence used at inference time; training-time quantization-aware methods (QAT, QAD) would require simulating the autoregressive cache during forward passes at training time. (p.36, §4.3) ^nem-62
- Standard INT16 quantization did not fix the verbosity issue because the SSM cache has wide dynamic range, so INT16 representation without per-block scaling underflows the dynamic range. (p.36, §4.3) ^nem-63
- The fix: FP16 with stochastic rounding (SR) before casting. RTNE (round-to-nearest-ties-even) introduces systematic bias in quantization, and in a recurrent setting this bias accumulates coherently over steps. SR has zero mean error in expectation, so the systematic drift is replaced with zero-mean noise. Per-block FP32 scaling over blocks of 128 along the state dimension also effectively expanded dynamic range to fix INT16 issues. (p.36–37, §4.3) ^nem-64

> connection: The SSM cache quantization sensitivity is a direct manifestation of the recurrent computation pattern's fragility: errors compound across steps because each output is a function of all previous states (via the transition matrix product). This is structurally the inverse of the attention KV-cache, where each stored key-value pair is independent — quantization error in one token's KV entry cannot propagate to contaminate other tokens' retrievals. The SSM state is a compressed summary of the whole context, so any error in it corrupts all future computations that depend on it. ^nem-65

> agent inference: The verbosity increase specifically (not accuracy decrease) is a subtle failure mode: the model becomes less coherent and more repetitive but maintains approximate accuracy on benchmarks that tolerate longer outputs. This suggests the recurrent state errors primarily corrupt the output format/termination signal rather than the knowledge content — consistent with the SSM ICL gap finding from the mamba-study (routing failure, not knowledge failure). The model "knows" the right answer but cannot terminate cleanly. ^nem-66

## §3.3 Post-trained Model Evaluations (p.31–32)

- On long-context benchmarks, Nemotron 3 Super substantially outperforms GPT-OSS-120B (RULER 512k: 95.22 vs 46.70; RULER 1M: 91.64 vs 22.30), and is competitive with Qwen-3.5-122B-A10B on most other tasks. (p.31, Table 5) ^nem-67
- Across agentic benchmarks, Nemotron 3 Super outperforms or is competitive with GPT-OSS-120B on SWE-Bench, Terminal Bench, and TauBench; it is generally competitive with Qwen-3.5-122B-A10B on some harnesses. (p.32, §3.3) ^nem-68

> comment: The long-context performance gap vs. GPT-OSS-120B (RULER 1M: 91.64 vs 22.30) is enormous — a 70+ point gap. This is almost certainly because GPT-OSS-120B is a pure dense Transformer, and its KV cache at 1M tokens is both memory-prohibitive and computationally too expensive for the evaluation setup. The hybrid model's advantage here is less "better architecture" and more "the pure Transformer is unable to actually run the full context in any practical setting." ^nem-69
