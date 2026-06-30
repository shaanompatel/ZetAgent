---
type: literature
source-file: corpus/mamba-study.pdf
title: "An Empirical Study of Mamba-based Language Models"
authors: [Waleffe, Byeon, Riach, Norick, Korthikanti, Dao, Gu, Hatamizadeh, Singh, Narayanan, Kulshreshtha, Singh, Casper, Kautz, Shoeybi, Catanzaro]
year: 2024
ingested: 2026-06-22
status: distilled
---

# An Empirical Study of Mamba-based Language Models — literature notes

Notes follow the document, grouped by region. **Source notes** (plain bullets) restate what the document says and carry a page/section anchor + block ID. **Reader notes** (`> <tag>:` blockquote asides) are the agent's own thinking and carry a block ID; an anchor only when a span prompted them.

## Abstract / Introduction (p.1–2)

- Previous comparisons of SSM-based and Transformer models have been limited to small scale (<3B parameters, <1T tokens); this paper presents a controlled comparison of 8B-parameter Mamba, Mamba-2, Mamba-2-Hybrid (43% Mamba-2, 7% self-attention, 50% MLP), and Transformer models trained on the same data for up to 3.5T tokens. (p.1, §Abstract) ^ms-01
- At 8B scale and up to 3.5T training tokens, pure SSM models (Mamba and Mamba-2) match or exceed Transformers on many downstream tasks but lag on tasks requiring strong copying or in-context learning, such as five-shot MMLU and Phonebook Lookup. (p.1, §Abstract) ^ms-02
  > connection: This is the large-scale empirical confirmation of what the Mamba paper (already in the kasten) established at smaller scale: the Mamba zettel `selective-ssms-match-transformer-quality-at-linear-time-complexity` covers the quality match claim, but it was scoped to ≤1.3B parameters. This study extends (or qualifies) that claim to 8B. ^ms-03
- The 8B Mamba-2-Hybrid exceeds the 8B Transformer on all 12 standard tasks evaluated (+2.65 pts on average) and is up to 8× faster at inference for long contexts due to its smaller KV cache (only 4 attention layers vs. 32 for the pure Transformer). (p.1–2, §Abstract) ^ms-04
  > comment: The inference speedup comes from the same KV-cache reduction principle the `ssm-state-and-kv-cache-are-the-same-memory-tradeoff` zettel discusses. The hybrid is not 8× faster because of SSM efficiency alone, but because the attention layers are drastically reduced, reducing KV-cache growth proportionally. ^ms-05
- The hybrid model can generalize beyond its trained sequence length because it uses global (not windowed) attention without explicit position encodings; windowed-attention hybrids (like Griffin) exhibit accuracy degradation at contexts between window size and pretraining length. (p.3, §1) ^ms-06
  > comment: This is an important contrast with the GDN-paper's hybrid (which used sliding window attention). This study uses full global attention in its sparse attention layers, which allows generalization beyond trained length — but at the cost of losing the full inference speedup SWA would give. ^ms-07

## §2 Preliminaries: Model Implementation (p.3–4)

- Mamba requires two all-reduces per layer (tensor-parallel communication) vs. one for Transformers, increasing communication overhead for large-scale training; Mamba-2 requires only one all-reduce per layer (using GroupNorm instead of LayerNorm), making it more communication-efficient for tensor parallelism. (p.3, §2.1) ^ms-08
- Training data: 1.1T and 3.5T token datasets, 70% English / 15% non-English / 15% code, 256K SentencePiece vocabulary — same for all architectures to ensure controlled comparison. (p.4, §2.2) ^ms-09
- Evaluation tasks fall into three tiers: standard short-context NLU (12 tasks, including MMLU, ARC, HellaSwag), natural long-context (9 tasks, including NarrativeQA, HotpotQA, Musique, from LongBench), and synthetic long-context (Phonebook + 13 RULER tasks including NIAH, Variable Tracking, and aggregation tasks). (p.4, §2.3) ^ms-10

## §3 Mamba and Mamba-2 vs. Transformers (p.5–8)

### §3.3.1 Downstream Language Modeling Tasks

- At 1.1T training tokens, Mamba and Mamba-2 models match or exceed the Transformer on most standard tasks (WinoGrande, PIQA, HellaSwag, ARC-Easy, ARC-Challenge) but lag significantly on MMLU: Mamba-2 five-shot MMLU is 17 points lower than the Transformer's (29.19 vs. 46.28). (p.5–6, §3.3.1, Table 2) ^ms-11
- At 3.5T training tokens, Mamba-2 closes the gap substantially: five-shot MMLU rises to 48.7, vs. 50.07 for the Transformer. Average accuracy on 12 standard tasks is 64.16 for Mamba-2 vs. 62.35 for the Transformer — Mamba-2 now exceeds the Transformer on average. (p.6, §3.3.1, Table 3) ^ms-12
  > comment: The token-volume dependency is striking. With 1.1T tokens the SSM model is 17 MMLU points behind; with 3.5T tokens it nearly closes the gap (1.37 points). This is not a structural architectural difference but a data-efficiency difference on this specific benchmark format. ^ms-13

### §3.3.2 A Closer Look at MMLU

- When MMLU is reformulated as a "cloze" task (the model is given only the question and must score the full text of each answer, rather than routing to a single letter A/B/C/D), pure SSM models match or exceed Transformer performance even at 1.1T tokens. The gap only appears in standard and choice-text-in-targets formulations, which require the model to route information to a single token. (p.6–7, §3.3.2, Table 4) ^ms-14
  > comment: This is a genuinely important diagnostic. The SSMs contain the same factual knowledge as the Transformer (evidenced by cloze performance), but they are worse at routing that knowledge into a specific answer token when given several in-context examples. This is a formatting/ICL capability gap, not a knowledge gap. ^ms-15
- The hypothesis: self-attention layers are particularly effective at learning from in-context examples to route answers to a single token, a task that requires selectively copying information from earlier in the context (the in-context examples) to influence a later token (the answer). Pure SSMs lack this mechanism. (p.7, §3.3.2) ^ms-16
  > connection: This connects to the `attention-is-content-addressing-over-key-value-memory` zettel — the specific capability attention provides that SSMs lack is the ability to directly retrieve from specific earlier context positions for output routing. ^ms-17

### §3.3.3 Copying Tasks: Phonebook

- On the Phonebook task (in-context learning of name → phone number associations, then exact recall), the 8B Transformer achieves near-100% accuracy up to the full pretraining context length (4096 tokens). Both Mamba and Mamba-2 begin to fail at approximately 500 tokens — well short of their context length. (p.7–8, §3.3.3, Figure 3a) ^ms-18
- Pure SSMs show "fuzzy memory" on the Phonebook task: they cannot recall the exact phone number but produce numbers that share multiple digits with the correct answer, suggesting the information is compressed into their running state but cannot be precisely recovered. (p.8, §3.3.3, Figure 3b) ^ms-19
  > comment: This "fuzzy memory" phenomenon is a direct empirical manifestation of the linear attention memory collision zettel's claim: the state compresses multiple key-value pairs, causing additive interference that prevents exact retrieval. The SSM state contains a superposition of the phonebook entries, not discrete retrievable entries. ^ms-20
- Even in the Reversed Phonebook formulation (where the model is told which entry it will be asked to recall *before* seeing the phonebook), pure SSMs still fail at longer lengths. The SSM cannot selectively store only the relevant entry because it processes the phonebook token by token without knowing in advance what to retain. (p.8, §3.3.3, Figure 3c) ^ms-21
  > connection: This result specifically challenges the Mamba paper's claim that selectivity enables filtering: for the Phonebook task, selectivity helps (knowing the target in advance lets the model allocate state better), but the fundamental bounded-state retrieval precision problem remains — it cannot precisely recover a single entry from a large compressed state. ^ms-22

## §4 Hybrid Mamba-Transformer Models (p.9–15)

### §4.1 Designing the Hybrid

- Ablation study on 130M hybrid models (24 layers total): validation loss is minimized when roughly 8% of layers are self-attention. This finding scales to 840M parameter models, and the optimal ratio is consistent with findings from Dao and Gu 2024. MLP ratio can range from 30%–50% without increasing model loss. (p.9, §4.1, Figure 4) ^ms-23
  > comment: 8% attention layers is approximately 1 attention layer per 12 total layers. This is a very sparse sprinkling of attention — enough to recover in-context learning capabilities but not enough to impose the full KV-cache memory burden of a pure Transformer. ^ms-24
- Hybrid models with global (non-windowed) self-attention do not need position embeddings (RoPE), and models trained without RoPE perform better on long-context extensions than those trained with RoPE. The first Mamba layer naturally learns to encode positional information. (p.9–10, §4.1) ^ms-25
  > comment: The positional encoding result is interesting in light of the `removing-recurrence-makes-order-a-learned-representation` zettel. In a hybrid, the Mamba layers supply implicit positional information (through their recurrent structure), freeing the global attention layers from needing explicit position encodings. ^ms-26
- Hybrid models with evenly distributed attention and MLP layers (the "no fixed block pattern" design) perform as well as repeated-block patterns with lower ordering overhead. The proportion of each layer type — not the exact sequencing pattern — primarily determines model quality. (p.10, §4.1) ^ms-27

### §4.2 Mamba-2-Hybrid 8B Architecture and Results

- The final Mamba-2-Hybrid 8B architecture: 56 total layers — 24 Mamba-2 (42.9%), 4 self-attention (7.1%), 28 MLP (50%) — with self-attention and MLP layers evenly distributed. Training efficiency: 29.9% MFU vs. 30.7% MFU for the equivalent Transformer, meaning nearly identical GPU utilization despite the architectural differences. (p.10, §4.2) ^ms-28
- Inference speedup: at long context lengths, Mamba-2-Hybrid generates tokens up to 8× faster than the Transformer, due to having only 4 attention layers (vs. 32) and thus a much smaller KV cache. At short contexts, generation speed is roughly equivalent. (p.11, §4.2, Figure 5) ^ms-29
- Mamba-2-Hybrid trained on 3.5T tokens achieves higher accuracy than the Transformer on all 12 standard NLU tasks, +2.65 points on average. On MMLU five-shot, the hybrid reaches 53.60 vs. 50.07 for the Transformer. The hybrid also closes the in-context learning gap that pure SSMs suffered. (p.11, §4.3.1, Table 7) ^ms-30
  > comment: The hybrid architecture solves the Transformer on standard benchmarks by adding a small fraction of attention layers. This strongly suggests that the attention layers are doing targeted, specialized work (in-context retrieval and routing) that the Mamba layers cannot do — a clear division of labor. ^ms-31

### §4.3.2 Long-Context Evaluation

- On natural long-context tasks (Table 9), 16K and 32K Mamba-2-Hybrid extensions are comparable to same-scale Transformers, but the Transformer models perform ~1 point better on multi-document QA tasks (e.g., HotpotQA in LongBench). The hypothesis is that SSM layers confuse documents in multi-document inputs when context is constructed by concatenating irrelevant documents (a training-data artifact of simple sequence packing). (p.12, §4.3.2) ^ms-32
- On the RULER synthetic long-context benchmark (13 tasks including NIAH, Variable Tracking, CWE, KWE), the 16K Mamba-2-Hybrid achieves 13 points higher average accuracy than the 16K Transformer (Table 10). The Transformer is specifically challenged by Variable Tracking — it copies the in-context demonstration answer rather than solving the task itself (a form of pattern-copy without comprehension). (p.12–13, §4.3.2, Table 10) ^ms-33
- Phonebook results for hybrid models: both 4K and long-context (16K, 32K, 128K) Mamba-2-Hybrid models perform Phonebook with near-perfect accuracy up to the trained context length, and can generalize slightly beyond it (4K hybrid reaches 5.5K). This contrasts with pure SSMs (fail at ~500 tokens) and with window-attention hybrids (which degrade as context approaches window size). (p.13–14, §4.3.2, Figure 7) ^ms-34
  > comment: The Phonebook result is the clearest evidence that a sparse addition of global attention layers is what enables exact in-context retrieval. The global (not windowed) attention is the key: it can attend to any earlier position and directly copy-retrieve, which the SSM state cannot do precisely. ^ms-35

### §4.3.3 Prompt Format Sensitivity

- Hybrid models are more sensitive to prompt formatting than Transformer models; on some tasks (e.g., Musique), minor prompt changes cause large accuracy swings in the hybrid model but remain stable for the Transformer. Many evaluation prompts are optimized for Transformers, so hybrid model capabilities may be underestimated. (p.13, §4.3.2) ^ms-36
  > question: If hybrid model accuracy is format-sensitive in ways that pure Transformers are not, does this suggest the SSM layers and attention layers process prompt structure differently — and that the model's two subsystems may be routing information differently based on prompt format? This could be a structural vulnerability or simply a calibration issue. ^ms-37

## §5 Related Work (p.15)

- Jamba (Lieber et al., 2024) and Zamba (Glorioso et al., 2024) train Mamba-Attention hybrid models at 7B scale with MoE, and show quality/efficiency gains, but comparisons are not always controlled (different data, architectures, scales). This paper's contribution is the controlled apples-to-apples comparison. (p.15, §5) ^ms-38
- The key design insight from related work comparison: other hybrid models have manually designed architectures (attention after each MLP block, etc.), but this study finds the relative proportions of layer types — not the ordering pattern — primarily determines model quality. (p.15, §5) ^ms-39

## §6 Conclusion (p.16)

- Summary finding: pure SSMs match or exceed Transformers on most downstream tasks but are challenged by context-based information retrieval (copying) and in-context learning. Hybrid SSM-Transformer models (Mamba-2-Hybrid) exceed Transformers on all common benchmarks while retaining inference-time speedups. The paper is optimistic about SSM-based models for practical inference efficiency. (p.16, §6) ^ms-40
  > connection: The paper's conclusion revisits the same Mamba-kasten cluster from the other side: the Mamba paper (already kasten) showed SSMs can match Transformer *quality* at small scale; this paper says they match or beat at 8B but still fail on specific capability types (retrieval, ICL), which the hybrid resolves by adding minimal attention. The picture is now sharper: SSMs + tiny attention ≥ pure Transformer in quality and >> in inference efficiency. ^ms-41
