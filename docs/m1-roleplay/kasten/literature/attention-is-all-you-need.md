---
type: literature
source-file: corpus/attention-is-all-you-need.pdf
title: "Attention Is All You Need"
authors: [Vaswani, Shazeer, Parmar, Uszkoreit, Jones, Gomez, Kaiser, Polosukhin]
year: 2017
ingested: 2026-06-12
status: distilled
---

# Attention Is All You Need — literature notes

- Dominant sequence transduction models are encoder–decoder RNNs or CNNs with attention connecting the halves; the Transformer dispenses with recurrence and convolution entirely, using attention only. (p.1, abstract) ^aiayn-01
- Headline results: 28.4 BLEU on WMT 2014 EN–DE (over 2 BLEU above prior best including ensembles); 41.8 single-model SOTA on EN–FR after 3.5 days on 8 GPUs — a small fraction of prior training costs. (p.1, abstract) ^aiayn-02
- Recurrent models factor computation along symbol positions: hidden state h_t is a function of h_{t−1} and the input at t. This inherently sequential nature precludes parallelization within a training example, which becomes critical at longer sequence lengths because memory constraints limit batching across examples. (p.2, §1) ^aiayn-03
- Attention mechanisms allow modeling dependencies without regard to their distance in the input or output sequences; before this work they were almost always used together with a recurrent network rather than standalone. (p.2, §1) ^aiayn-04
- Prior efforts to reduce sequential computation (Extended Neural GPU, ByteNet, ConvS2S) use convolution; the number of operations needed to relate two arbitrary positions grows with their distance (linearly for ConvS2S, logarithmically for ByteNet), making distant dependencies harder to learn. The Transformer reduces this to a constant number of operations — at the cost of reduced effective resolution from averaging attention-weighted positions, which multi-head attention counteracts. (p.2, §2) ^aiayn-05
- Self-attention (intra-attention) relates different positions of a single sequence to compute a representation of that sequence; previously used in reading comprehension, summarization, entailment, sentence representations. (p.2, §2) ^aiayn-06
- The Transformer is claimed as the first transduction model relying entirely on self-attention, without sequence-aligned RNNs or convolution. (p.2, §2) ^aiayn-07
- Encoder: stack of N=6 identical layers, each with two sublayers — multi-head self-attention and a position-wise feed-forward network — with residual connections and layer normalization around each sublayer (LayerNorm(x + Sublayer(x))); all sublayers and embeddings output d_model=512. (p.3, §3.1) ^aiayn-08
- Decoder: also N=6, inserts a third sublayer doing multi-head attention over encoder output; decoder self-attention is masked (plus outputs offset right) so position i can only depend on known outputs at positions < i, preserving the autoregressive property. (p.3, §3.1) ^aiayn-09
- An attention function maps a query and a set of key–value pairs (all vectors) to an output: a weighted sum of the values, with each weight computed by a compatibility function of the query with the corresponding key. (p.3, §3.2) ^aiayn-10
- Scaled dot-product attention: Attention(Q,K,V) = softmax(QKᵀ/√d_k)V. Rationale for the scale factor: for large d_k, dot products of independent mean-0 variance-1 components have variance d_k, growing large in magnitude and pushing softmax into regions of extremely small gradient; dividing by √d_k counteracts this. (p.4, §3.2.1) ^aiayn-11
- Dot-product vs additive attention: similar theoretical complexity, but dot-product is much faster and more space-efficient in practice because it uses highly optimized matrix multiplication; additive attention outperforms *unscaled* dot-product for large d_k. (p.4, §3.2.1) ^aiayn-12
- Multi-head attention: project Q, K, V h=8 times with learned projections to d_k=d_v=d_model/h=64, attend in parallel, concatenate, project. Lets the model jointly attend to information from different representation subspaces at different positions — with a single head, averaging inhibits this. Total cost similar to single-head attention at full dimensionality. (p.4–5, §3.2.2) ^aiayn-13
- Attention is used three ways: encoder–decoder attention (queries from decoder, keys/values from encoder — every decoder position attends over all input positions), encoder self-attention, and masked decoder self-attention (illegal connections set to −∞ inside the softmax input). (p.5, §3.2.3) ^aiayn-14
- Position-wise FFN: two linear transformations with ReLU between, applied identically and separately at each position (equivalently two kernel-1 convolutions); d_model=512, d_ff=2048. (p.5, §3.3) ^aiayn-15
- The same weight matrix is shared between the two embedding layers and the pre-softmax linear transformation; embedding weights are multiplied by √d_model. (p.5, §3.4) ^aiayn-16
- With no recurrence or convolution, position information must be injected: sinusoidal positional encodings (geometric progression of wavelengths 2π to 10000·2π) are summed with embeddings. Chosen because for any fixed offset k, PE_{pos+k} is a linear function of PE_{pos} (hypothesized to ease learning relative attending), and because it may extrapolate to lengths beyond training; learned positional embeddings performed nearly identically. (p.6, §3.5) ^aiayn-17
- Table 1 per-layer comparison: self-attention O(n²·d) complexity, O(1) sequential ops, O(1) max path length; recurrent O(n·d²), O(n), O(n); convolutional O(k·n·d²), O(1), O(log_k n); restricted self-attention (neighborhood r) O(r·n·d), O(1), O(n/r). (p.6, Table 1) ^aiayn-18
- Three desiderata motivate self-attention: total per-layer complexity, parallelizable computation (minimum sequential operations), and path length between long-range dependencies — the shorter the forward/backward signal paths between any two positions, the easier it is to learn long-range dependencies. (p.6, §4) ^aiayn-19
- Self-attention is cheaper than recurrence when sequence length n < representation dimension d, the common case for sentence-level MT with word-piece/byte-pair representations; for very long sequences, restricted self-attention (window r around each position) is flagged as future work, raising max path to O(n/r). (p.6–7, §4) ^aiayn-20
- Side benefit: interpretability — individual attention heads clearly learn different tasks, and many appear to exhibit behavior related to syntactic and semantic sentence structure. (p.7, §4) ^aiayn-21
- Training data: WMT 2014 EN–DE, ~4.5M sentence pairs, byte-pair encoding with shared ~37k vocab; EN–FR 36M sentences, 32k word-piece vocab; batches ~25k source + 25k target tokens. (p.7, §5.1) ^aiayn-22
- Hardware/schedule: one machine, 8 P100s; base model 100k steps ≈ 12 hours; big model 300k steps ≈ 3.5 days. (p.7, §5.2) ^aiayn-23
- Adam with learning rate increasing linearly for 4000 warmup steps then decaying proportional to inverse square root of step number. (p.7, §5.3) ^aiayn-24
- Regularization: dropout 0.1 on each sublayer output and on embedding+PE sums; label smoothing 0.1 — hurts perplexity (model learns to be more unsure) but improves accuracy and BLEU. (p.7–8, §5.4) ^aiayn-25
- Results (Table 2): base model 27.3 EN–DE already beats all previously published models and ensembles at a fraction of training FLOPs (3.3·10¹⁸); big model 28.4 EN–DE / 41.8 EN–FR. (p.8, §6.1, Table 2) ^aiayn-26
- Ablations (Table 3): single-head is 0.9 BLEU worse than best; too many heads also degrades; reducing attention key size d_k hurts quality — suggesting compatibility determination is not easy and a more sophisticated function than dot product may help; bigger models better; dropout very helpful; learned positional embeddings ≈ sinusoidal. (p.9, §6.2, Table 3) ^aiayn-27
- Generalization: a 4-layer Transformer on English constituency parsing beats most prior models even in the WSJ-only 40K-sentence small-data regime, despite no task-specific tuning. (p.9–10, §6.3, Table 4) ^aiayn-28
- Conclusion/future work: extend to other modalities, investigate local/restricted attention for large inputs and outputs, make generation less sequential. (p.10, §7) ^aiayn-29

## Pass 1b — recall sweep (finer ideas; block IDs continue in creation order, so they read non-monotonically against document order — never renumbered)

- The decoder is auto-regressive: at each generation step it consumes the previously generated symbols as additional input. (p.2–3, §3) ^aiayn-30
- All sublayers and the embedding layers output the same dimension d_model=512 specifically so the residual connections can sum their inputs and outputs. (p.3, §3.1) ^aiayn-31
- Encoder–decoder attention is explicitly framed as mimicking the typical attention of sequence-to-sequence models. (p.5, §3.2.3) ^aiayn-32
- Effective resolution is reduced by averaging attention-weighted positions — the cost of relating positions in a constant number of operations — and multi-head attention is the stated counter to this averaging. (p.2, §2; p.4–5, §3.2.2) ^aiayn-33
- Inference uses beam search (beam size 4, length penalty α=0.6); maximum output length set to input length + 50, with early termination when possible. (p.8, §6.1) ^aiayn-34
- Reported single models are checkpoint averages: last 5 checkpoints (10-minute intervals) for base, last 20 for big. (p.8, §6.1) ^aiayn-35
- Separable convolutions cut convolution complexity to O(k·n·d + n·d²); even at kernel width k=n, a separable convolution equals the cost of a self-attention layer plus a point-wise feed-forward layer — the combination the Transformer uses. (p.7, §4) ^aiayn-36
- The position-wise feed-forward network is equivalently described as two convolutions with kernel size 1. (p.5, §3.3) ^aiayn-37
