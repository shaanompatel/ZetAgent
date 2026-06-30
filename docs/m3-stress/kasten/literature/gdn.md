---
type: literature
source-file: corpus/gdn.pdf
title: "Gated Delta Networks: Improving Mamba2 with Delta Rule"
authors: [Yang, Kautz, Hatamizadeh]
year: 2025
ingested: 2026-06-22
status: distilled
---

# Gated Delta Networks: Improving Mamba2 with Delta Rule — literature notes

Notes follow the document, grouped by region. **Source notes** (plain bullets) restate what the document says and carry a page/section anchor + block ID. **Reader notes** (`> <tag>:` blockquote asides) are the agent's own thinking and carry a block ID; an anchor only when a span prompted them.

## Abstract and §1 Introduction (p.1–2)

- Linear Transformers replace softmax attention with kernelized dot-product linear attention and can be recast as linear RNNs with matrix-valued states, substantially reducing memory at inference. (p.1, §1) ^gdn-01
- Early linear Transformers underperformed standard Transformers on language modeling; recent work adding data-dependent gating (GLA, Mamba2) has narrowed the gap. (p.1, §1) ^gdn-02
- Linear Transformers implement an outer-product-based key-value associative memory; the number of orthogonal key-value pairs they can store is bounded by the model's dimensionality, causing "memory collisions" when sequence length exceeds that bound. (p.1, §1) ^gdn-03
  > connection: This is exactly the finite-capacity side of the sequence-modeling-is-context-compression framing from the Mamba kasten. The collision framing is a sharper, more concrete statement of why bounded state hurts retrieval. Candidate zettel. ^gdn-04
- Mamba2 adds a scalar-valued data-dependent decay α_t ∈ (0,1) to the linear attention recurrence: **S**_t = α_t **S**_{t-1} + v_t k_t^T. This uniformly decays all key-value associations at each step, enabling memory clearance but without distinguishing which associations to retain. (p.1–2, §1) ^gdn-05
  > question: Uniform decay means the model forgets fast and slow information at the same rate. This seems structurally analogous to LTI SSMs: both apply the same dynamics to all positions without content-dependence, just in memory space rather than state space. Is the Mamba2 gating a partial selectivity win or still a form of content-blindness? ^gdn-06
- DeltaNet (the linear Transformer with the delta rule) selectively updates memory by replacing the old value for a given key with a new one: **S**_t = **S**_{t-1} - (**S**_{t-1} k_t) k_t^T + v_t k_t^T = **S**_{t-1}(I - β_t k_t k_t^T) + β_t v_t k_t^T. This targeted write is more precise but lacks a mechanism to clear unrelated old information rapidly. (p.2, §1) ^gdn-07
  > connection: The delta rule is the Hebbian anti-learning rule (Widrow & Hoff, 1960); it corrects the current prediction error for a specific key. This is test-time online learning of the key-value mapping. ^gdn-08
- The paper's core observation: gating and the delta rule are complementary — gating enables rapid memory erasure, the delta rule enables targeted precision writes. The proposed gated delta rule combines both: **S**_t = **S**_{t-1}(α_t(I - β_t k_t k_t^T)) + β_t v_t k_t^T. (p.2, §1) ^gdn-09
  > comment: This is a genuinely elegant unification. The α_t → 0 limit collapses to pure erasure (forget everything fast); α_t → 1 limit collapses to the pure delta rule (only correct the specific key-value pair). The two axes of memory management become tunable continuous parameters. ^gdn-10

## §2 Preliminary (p.2–4)

### §2.1 Mamba2: Linear Attention with Decay

- The vanilla linear Transformer (without normalization or key/query activations) can be written as a linear recurrence: **S**_t = **S**_{t-1} + v_t k_t^T, with output o_t = **S**_t q_t. This is equivalent to computing O = (QK^T ⊙ M)V where M is the causal mask. (p.2, §2.1) ^gdn-11
  > connection: This is the same state-space duality (recurrence ↔ parallel matrix form) that Mamba used for its convolution form. The linear Transformer's matrix form is O = (QK^T ⊙ M)V — this is linear attention without the softmax normalization. The parallel form exists here too. ^gdn-12
- Adding a data-dependent scalar decay α_t to the linear recurrence yields Mamba2: **S**_t = α_t **S**_{t-1} + v_t k_t^T, with cumulative decay product γ_j = ∏_{i=1}^{j} α_i yielding o_t = ∑_i (γ_t/γ_i) v_i (k_i^T q_t). The parallel form is O = ((QK^T) ⊙ Γ)V where Γ is a decay-aware causal mask. (p.2–3, §2.1) ^gdn-13
- The chunkwise parallel form splits sequences into chunks of size C, computing within-chunk outputs using the parallel form and carrying forward the final chunk state. This is the key to hardware-efficient training: it allows tensor-core-based matrix multiplications at chunk granularity. (p.3, §2.1) ^gdn-14
  > connection: This is exactly how Mamba's hardware-aware scan worked — the chunkwise algorithm trades perfect recurrence efficiency for GPU-friendly matrix operations. The pattern of hiding the full state from HBM by processing in chunks is shared. ^gdn-15

### §2.2 Delta Networks: Linear Attention with Delta Rule

- The delta rule transition matrix is a generalized Householder reflection: (I - β_t k_t k_t^T). When β_t ∈ (0,1), this softly erases the projection of the current state onto k_t's direction, then adds a new value in that direction. With β_t ∈ (0,2), it can be a true Householder (negative eigenvalue), enabling state-tracking beyond TC^0 complexity. (p.3–4, §2.2) ^gdn-16
  > comment: The identity-plus-low-rank structure of the DeltaNet transition (I - β_t k_t k_t^T) contrasts with Mamba2's diagonal (α_t I). The low-rank structure allows targeted, directional memory updates rather than uniform scalar scaling — this is what makes the delta rule more expressive for associative recall. ^gdn-17
- DeltaNet's chunkwise parallel form uses the WY representation (Bischof & Loan, 1985) to express cumulative products of generalized Householder matrices efficiently, enabling hardware-efficient training. Prior to Yang et al. (2024b), DeltaNet was computationally infeasible for large-scale training despite its strong theoretical memory properties. (p.3–4, §2.2) ^gdn-18
  > question: The WY representation compresses a product of Householder matrices into a compact form. Why is this the key unlock? Because the naive product of T Householder matrices requires O(T) sequential multiplications; the WY form gives a d_k × d_k matrix product instead. Same principle as the parallel scan — avoid sequential intermediates. ^gdn-19

## §3 Gated Delta Networks (p.4–6)

### §3.1 Formulation: Gated Delta Rule

- The gated delta rule: **S**_t = **S**_{t-1}(α_t(I - β_t k_t k_t^T)) + β_t v_t k_t^T. This is a single recurrence that nests the gating scalar inside the Householder transition, producing a decay-modulated directional update. (p.4, §3.1, Eq. 10) ^gdn-20
- The paper situates GDN within the online learning framework (Liu et al., 2024): the hidden state S can be seen as a fast weight matrix minimizing a regression loss ‖S_t k_t - v_t‖² via test-time SGD. The gated delta rule adds an adaptive weight decay α_t to the SGD update — a well-known technique in deep learning (L2 regularization). (p.4–5, §3.1) ^gdn-21
  > comment: This is a deep and clarifying connection. The linear Transformer state S is literally a gradient-updated weight matrix, and the delta rule is one step of SGD on the regression objective ½‖Sk_t - v_t‖². Weight decay (α_t) in SGD corresponds to exponential memory decay in the recurrence. "Gated delta rule = SGD with weight decay" is a crisp unification. ^gdn-22
- From the online learning perspective: pure Linear Attention uses negative inner-product loss and no weight decay; Mamba2 uses negative inner-product loss with scalar weight decay (α_t I); DeltaNet uses the correct regression loss ‖S k_t - v_t‖² without weight decay; Gated DeltaNet uses the regression loss with adaptive weight decay. (p.4–5, §3.1, Table 1) ^gdn-23
  > comment: Table 1 makes the hierarchy of expressiveness explicit: DeltaNet has the better loss but Mamba2 has the better forgetting mechanism. Gated DeltaNet is uniquely positioned at the intersection of both. The online learning lens is more analytically clean than treating these as ad hoc architecture choices. ^gdn-24

### §3.2 Case Study: S-NIAH (p.5–6)

- The Single Needle In A Haystack (S-NIAH) benchmark from RULER (Hsieh et al., 2024) tests three memory challenges: S-NIAH-1 (long retention of a synthetic key-value pair), S-NIAH-2 (retrieval from within a long real-world essay, testing memory management), S-NIAH-3 (retrieval of a UUID value, testing pattern memorization). (p.5, §3.2) ^gdn-25
- On S-NIAH-1 (long retention), DeltaNet achieves near-perfect recall at all lengths (decay hurts; delta rule helps). Mamba2 degrades sharply beyond 2K due to uniform decay forgetting the key-value pair. Gated DeltaNet is between: the delta rule preserves what matters, gating causes some forgetting. (p.5, §3.2, Table 2) ^gdn-26
  > comment: This is a clean diagnostic decomposition: the S-NIAH-1 result shows that decay is the culprit for Mamba2's long-range failure, not any property of the sequence content. It also shows Gated DeltaNet sacrifices some long-range retention for better forgetting elsewhere — a conscious tradeoff. ^gdn-27
- On S-NIAH-2/3 (memory management with real-world noise), Mamba2 and Gated DeltaNet outperform DeltaNet because gating enables filtering of irrelevant information. DeltaNet's lack of a rapid-erasure mechanism causes it to accumulate noise until memory collisions dominate. (p.5–6, §3.2) ^gdn-28
  > connection: This directly instantiates the context-compression framing: fixed-capacity state with no selectivity on what to erase accumulates noise. Mamba2 and GDN both address this by adding controlled forgetting. The difference from LTI SSMs (which also can't filter) is that here the forgetting is content-driven (α_t depends on input). ^gdn-29

### §3.3 Hardware-Efficient Chunkwise Training (p.6)

- The GDN chunkwise algorithm extends DeltaNet's WY-based parallel form by incorporating the gating terms α_t. The key insight: since F^r_{[t]} = γ^r_{[t]} P^r_{[t]} (the gated decay scales the Householder product), the WY representation and the chunkwise structure of DeltaNet remain intact; gating adds only marginal overhead. (p.6, §3.3) ^gdn-30
- The GDN chunkwise updates (eqs. 11–12) are structural extensions of DeltaNet's eqs. (8–9): gating factors are folded into the decayed query/key/value vectors and the decayed state carry-forward. The resulting algorithm uses the same tensor-core matrix multiplications, enabling hardware-efficient training comparable to DeltaNet and Mamba2. (p.6, §3.3) ^gdn-31
  > comment: The claim that "gating adds only marginal overhead" relies on the neat algebraic nesting. If α_t were matrix-valued rather than scalar, this would not work. The restriction to scalar gating is not incidental — it's what makes the WY form extendable. ^gdn-32

### §3.4 GDN and Hybrid Models (p.6)

- The GDN token mixer block follows Llama's macro architecture with SwiGLU MLP layers, replacing self-attention with the gated delta rule. Queries, keys, values are generated through linear projection, short convolution, and SiLU, with L2 normalization applied to q, k for training stability. (p.6, §3.4) ^gdn-33
- Hybrid models (GatedDeltaNet-H1, H2) combine GDN layers with Sliding Window Attention (SWA) and/or Mamba2 layers. The motivation: pure linear recurrent models struggle with local shifts and comparisons (limited local structure modeling), and fixed state makes exact retrieval hard. SWA handles local context; GDN handles long-range memory. (p.6, §3.4) ^gdn-34
  > comment: The hybrid design admits a fundamental limitation of linear attention and SSMs: they are poor at modeling *local* relationships precisely. Attention's quadratic cost is only a problem at long range; at local windows it is cheap and very accurate. This is why SWA + linear recurrence is a natural hybrid — the two mechanisms are complementary by their failure modes, not just by their costs. ^gdn-35
  > connection: This mirrors the same insight behind Mamba's hybrid models and Samba: attention handles what recurrence cannot (local structure, exact retrieval from short windows), recurrence handles what attention cannot (long context without quadratic cost). The hybrid is the honest acknowledgment that neither mechanism alone solves the full tradeoff. ^gdn-36

## §4 Experiments (p.7–9)

- On language modeling (perplexity) and zero-shot common-sense reasoning at 400M and 1.3B parameters, Gated DeltaNet consistently outperforms all pure recurrent baselines (RetNet, HGRN2, Mamba, Mamba2, DeltaNet) and matches or exceeds Transformer++ on some tasks. The hybrid variants (H1, H2) outperform even Transformer++. (p.7, §4, Tables 3 and 3 continued) ^gdn-37
- On in-context retrieval tasks (SWDE, SQD, FDA, TQA, NQ, Drop), pure linear recurrent models significantly underperform Transformer++. Gated DeltaNet is the best pure recurrent model but still lags. Hybrid models achieve competitive performance. (p.7–8, §4, Table 4) ^gdn-38
  > comment: The retrieval gap is not fully closed by GDN. This suggests that content-addressable exact retrieval (finding a specific key-value pair among many) may require the full attention mechanism or a much larger state. The delta rule improves recall precision but cannot match the zero-loss retrieval of softmax attention. ^gdn-39
- On length extrapolation to 20K tokens (Figure 2, six long-context benchmarks), Gated DeltaNet achieves the lowest perplexity among pure recurrent models and the most stable performance curve, reflecting better memory management. Hybrid models further improve by offloading local context to SWA. (p.8, §4) ^gdn-40
- On LongBench (14 long-context understanding tasks), Gated DeltaNet is the best pure recurrent model, with particular advantages in single-doc QA, few-shot in-context learning, and code tasks. Hybrid GDN-H2 achieves the best overall average across all models tested. (p.8–9, §4, Table 5) ^gdn-41
- Training throughput (Figure 3): GDN has essentially the same training throughput as DeltaNet (the gated delta rule adds only marginal compute overhead). Both are 2–3K tokens/sec slower than Mamba2 due to more expressive transition matrices. Hybrid H1 maintains compelling training throughput across all sequence lengths. (p.8, §4) ^gdn-42
  > question: Is the throughput cost of the (I - β_t k_t k_t^T) structure fixed or does it scale with some dimension? The paper says "marginal" but does not quantify the constant. For very large state dimensions this could matter. ^gdn-43

## §5 Related Work (p.9–10)

- The transition from data-independent to data-dependent decay in linear RNNs (S4 → HGRN → Mamba/Mamba2 → GLA) follows the same trajectory as the evolution from LTI SSMs to selective SSMs in the Mamba paper: selectivity/gating consistently improves performance. (p.9, §5) ^gdn-44
- The delta rule's memory capacity advantage over Hebbian rules is grounded in earlier neural network theory (Gardner, 1988; Prados & Kak, 1989). DeltaNet leverages this while linear Transformers rely on Hebbian-like rules (outer-product accumulation). The capacity advantage is most visible in synthetic in-context retrieval tasks. (p.9–10, §5) ^gdn-45
  > connection: The delta rule vs. Hebbian distinction maps onto the content-addressing framing: Hebbian outer-product accumulation (standard linear attention) is equivalent to summing key-value outer products, which accumulates interference between them as the state grows. The delta rule reduces this interference by subtracting the old association before adding the new one. ^gdn-46
- Modern forget gates in linear RNNs differ from LSTM forget gates by removing the dependency on the previous hidden state, relying only on the current input. This enables parallelism across sequence lengths. The paper notes GDN's forget gate follows this modern form. (p.9, §5) ^gdn-47
  > connection: This connects back to the Mamba kasten's `rnn-gating-is-a-special-case-of-ssm-discretization` zettel: the modern forget gate (input-only) is the Mamba Δ gate; the Householder transition matrix is the more expressive alternative in the same family. Both are forms of the same principled discretization. ^gdn-48
- From the fast weight programming / test-time training perspective (Irie et al., 2022; Sun et al., 2024): the hidden state S is literally a weight matrix that the model learns to write and read during inference. The gated delta rule is test-time SGD with weight decay on an online regression objective. This connects to Titans (Behrouz et al., 2024) which explicitly uses gradient-based test-time updates. (p.5, p.9–10) ^gdn-49
  > comment: Fast weight programming is the theoretical unification behind this family. Viewing S as a differentiable memory that the model reads and writes positions GDN, DeltaNet, Mamba, and linear attention as all instances of learned associative memory — differing in what write rule they use. This is a richer framing than "recurrent models." ^gdn-50
- The DeltaNet transition matrix (I - β_t k_t k_t^T) is identity-plus-low-rank, more flexible than Mamba2's diagonal (α_t I). This structural advantage enables reasoning beyond TC^0 complexity (Merrill et al., 2024) and state tracking, potentially important for coding and formal reasoning tasks. (p.9–10, §5) ^gdn-51
  > question: Diagonal transitions (Mamba2) vs. low-rank Householder transitions (DeltaNet) vs. products of Householders (DeltaProduct) form a hierarchy of expressiveness. Is this formally a universal approximation hierarchy? The paper implies but does not prove this. ^gdn-52
