---
type: literature
source-file: corpus/attention-is-all-you-need.pdf
title: "Attention Is All You Need"
authors: [Vaswani, Shazeer, Parmar, Uszkoreit, Jones, Gomez, Kaiser, Polosukhin]
year: 2017
ingested: 2026-06-16
status: distilled
---

# Attention Is All You Need — literature notes

Notes appear in document order. Each is atomic-ish, faithful, and carries (a) a page/section
anchor and (b) an Obsidian block ID for inbound links from zettels.

- The dominant approach to sequence transduction before this work used recurrent or convolutional encoder-decoder architectures, often augmented with attention mechanisms. (p.1, Abstract) ^aiayn-01

- Recurrent models compute hidden state h_t as a function of h_{t−1} and input at position t, forcing strictly sequential processing of a training example position by position. This sequential constraint precludes parallelization within a training example. (p.2, §1) ^aiayn-02

- Memory constraints in recurrent models limit batch size at longer sequence lengths, making the sequential bottleneck worse as sequences grow. (p.2, §1) ^aiayn-03

- Attention mechanisms had been used in sequence models to allow dependency modeling regardless of distance, but almost always alongside a recurrent network, not replacing it. (p.2, §1) ^aiayn-04

- The Transformer is proposed as a model architecture that abandons recurrence entirely, relying solely on attention to draw global dependencies between input and output, enabling significantly more parallelization. (p.2, §1) ^aiayn-05

- The Transformer reached a new state-of-the-art in translation quality after training for as little as twelve hours on eight P100 GPUs. (p.2, §1) ^aiayn-06

- Convolutional approaches (Extended Neural GPU, ByteNet, ConvS2S) reduce sequential computation but still require O(n) or O(log_k(n)) operations to relate signals from distant positions, making long-range dependency learning harder. (p.2, §2) ^aiayn-07

- In the Transformer, the number of operations required to relate any two positions is constant (O(1)), at the cost of reduced effective resolution due to averaging attention-weighted positions; Multi-Head Attention is used to counteract this. (p.2, §2) ^aiayn-08

- Self-attention (intra-attention) relates different positions within a single sequence to compute a sequence representation; it had been used successfully in reading comprehension, abstractive summarization, textual entailment, and sentence representation tasks before this paper. (p.2, §2) ^aiayn-09

- The Transformer is claimed to be the first transduction model relying entirely on self-attention, without sequence-aligned RNNs or convolution. (p.2, §2) ^aiayn-10

- The encoder-decoder architecture maps an input sequence (x_1,...,x_n) to continuous representations z = (z_1,...,z_n), then the decoder generates output (y_1,...,y_m) one element at a time, consuming previous outputs auto-regressively. (p.2, §3) ^aiayn-11

- The Transformer encoder is a stack of N=6 identical layers, each with two sub-layers: a multi-head self-attention mechanism and a position-wise feed-forward network. Residual connections and layer normalization wrap each sub-layer: output = LayerNorm(x + Sublayer(x)). All sub-layers and embeddings produce output of dimension d_model = 512. (p.3, §3.1) ^aiayn-12

- The Transformer decoder is also a stack of N=6 identical layers. It adds a third sub-layer performing multi-head attention over the encoder output. The decoder's self-attention sub-layer is modified with masking: positions are prevented from attending to subsequent positions by setting those attention values to −∞ before softmax. Combined with output embeddings offset by one position, this ensures position i can only attend to outputs at positions less than i, preserving auto-regressive generation. (p.3, §3.1) ^aiayn-13

- An attention function maps a query and a set of key-value pairs to an output, computed as a weighted sum of values where weights are a compatibility function of the query with each key. (p.3–4, §3.2) ^aiayn-14

- Scaled Dot-Product Attention: queries and keys have dimension d_k, values have dimension d_v. Compute dot products of query with all keys, divide by √d_k, apply softmax to get weights on values. Formula: Attention(Q,K,V) = softmax(QK^T / √d_k) V. (p.4, §3.2.1) ^aiayn-15

- The two most common attention functions are additive attention (using a feed-forward network with one hidden layer) and dot-product attention. Dot-product attention is faster and more space-efficient in practice due to optimized matrix multiplication code; they are similar in theoretical complexity. (p.4, §3.2.1) ^aiayn-16

- For small d_k the two attention mechanisms perform similarly, but for large d_k additive attention outperforms unscaled dot-product attention. Suspected cause: large dot products push the softmax into regions of extremely small gradients. Scaling by 1/√d_k counteracts this. (p.4, §3.2.1) ^aiayn-17

- Footnote: if q and k have independent random components with mean 0 and variance 1, their dot product has mean 0 and variance d_k, explaining why dot products grow large in magnitude with d_k. (p.4, footnote 4) ^aiayn-18

- Multi-Head Attention projects queries, keys, and values h times with different learned linear projections to d_k, d_k, and d_v dimensions respectively; attention is run in parallel on each projected version; outputs are concatenated and projected. MultiHead(Q,K,V) = Concat(head_1,...,head_h)W^O where head_i = Attention(QW_i^Q, KW_i^K, VW_i^V). (p.4–5, §3.2.2) ^aiayn-19

- Multi-head attention allows the model to jointly attend to information from different representation subspaces at different positions; a single attention head would be forced to average, suppressing this. (p.5, §3.2.2) ^aiayn-20

- In this work h=8 heads; d_k = d_v = d_model/h = 64. The reduced per-head dimension makes total computational cost similar to single-head attention at full dimensionality. (p.5, §3.2.2) ^aiayn-21

- The Transformer uses multi-head attention in three distinct roles: (1) encoder-decoder attention — queries from decoder, keys/values from encoder, so each decoder position attends over all encoder positions; (2) encoder self-attention — all of keys, values, queries from the previous encoder layer; (3) decoder self-attention — same but masked to prevent attending to future positions. (p.5, §3.2.3) ^aiayn-22

- Each encoder and decoder layer includes a position-wise feed-forward network applied identically and independently to each position: FFN(x) = max(0, xW_1 + b_1)W_2 + b_2. The inner layer has dimensionality d_ff = 2048; input/output dimensionality is d_model = 512. Parameters are shared across positions within a layer but differ across layers. (p.5, §3.3) ^aiayn-23

- The FFN can be described as two convolutions with kernel size 1; it introduces non-linearity and per-position transformation absent from the attention mechanism itself. (p.5, §3.3) ^aiayn-24

- Learned embeddings convert input and output tokens to vectors of dimension d_model. The same weight matrix is shared between the two embedding layers and the pre-softmax linear transformation; embedding weights are multiplied by √d_model. (p.5, §3.4) ^aiayn-25

- Positional encoding is added to input embeddings at the bottom of encoder and decoder stacks to inject position information absent from the attention mechanism. Encodings have same dimension d_model as embeddings so they can be summed. (p.6, §3.5) ^aiayn-26

- Sinusoidal positional encodings used: PE(pos,2i) = sin(pos/10000^{2i/d_model}), PE(pos,2i+1) = cos(pos/10000^{2i/d_model}). Each dimension corresponds to a sinusoid; wavelengths form a geometric progression from 2π to 10000·2π. Chosen because any fixed offset k's PE can be represented as a linear function of the current PE, hypothesizing the model can learn relative positions. (p.6, §3.5) ^aiayn-27

- Learned positional embeddings were also tested and produced nearly identical results (Table 3, row E). Sinusoidal chosen because it may allow extrapolation to sequence lengths longer than those seen during training. (p.6, §3.5) ^aiayn-28

- Three desiderata for choosing self-attention over recurrence and convolution: (1) total computational complexity per layer, (2) amount of parallelizable computation (minimum sequential operations), (3) path length between long-range dependencies. (p.6, §4) ^aiayn-29

- Long-range dependency learning is affected by the path length between positions: shorter paths make it easier for gradients and signals to flow between distant positions. (p.6, §4) ^aiayn-30

- Table 1 comparison: Self-attention has O(n^2·d) complexity per layer, O(1) sequential operations, O(1) maximum path length. Recurrent has O(n·d^2) per layer, O(n) sequential ops, O(n) path length. Convolutional has O(k·n·d^2) per layer, O(1) sequential ops, O(log_k(n)) path length. Restricted self-attention (neighborhood r) has O(r·n·d) per layer, O(1) sequential ops, O(n/r) path length. (p.6, Table 1) ^aiayn-31

- Self-attention is faster than recurrent layers when sequence length n < representation dimensionality d, which is the typical case for sentence-level tasks. (p.7, §4) ^aiayn-32

- For very long sequences, restricted self-attention considering only a local neighborhood of size r around each position could be used, reducing path length to O(n/r). (p.7, §4) ^aiayn-33

- Single convolutional layers do not connect all input-output position pairs; connecting all pairs requires stacking O(n/k) layers (contiguous kernels) or O(log_k(n)) (dilated), making convolutions less suitable than self-attention for long-range dependencies. (p.7, §4) ^aiayn-34

- Self-attention may yield more interpretable models; attention distributions from the model, presented in the appendix, show individual heads clearly learn to perform different tasks and many appear to exhibit behavior related to syntactic and semantic structure. (p.7, §4) ^aiayn-35

- Training data: WMT 2014 English-German (4.5M sentence pairs, ~37000 BPE vocabulary); WMT 2014 English-French (36M sentences, 32000 word-piece vocabulary). Sentence pairs batched by approximate length, ~25000 source and 25000 target tokens per batch. (p.7, §5.1) ^aiayn-36

- Hardware: 8 NVIDIA P100 GPUs. Base models: 0.4 seconds/step, trained 100K steps (~12 hours). Big models: 1.0 second/step, trained 300K steps (3.5 days). (p.7, §5.2) ^aiayn-37

- Adam optimizer with β_1=0.9, β_2=0.98, ε=10^{-9}. Learning rate schedule: increase linearly for warmup_steps=4000 steps, then decrease proportionally to inverse square root of step number. Formula: lrate = d_model^{-0.5} · min(step_num^{-0.5}, step_num · warmup_steps^{-1.5}). (p.7, §5.3) ^aiayn-38

- Regularization: residual dropout applied to each sub-layer output before adding to sub-layer input and normalizing; also applied to embedding+positional encoding sums; base model P_drop = 0.1. (p.8, §5.4) ^aiayn-39

- Label smoothing with ε_ls = 0.1 was used during training; it hurts perplexity (model learns to be less certain) but improves accuracy and BLEU score. (p.8, §5.4) ^aiayn-40

- Transformer (big) achieved 28.4 BLEU on WMT 2014 EN-DE, outperforming all previous models including ensembles by more than 2.0 BLEU, at a training cost of 2.3×10^19 FLOPs (about 1/7 the cost of the next-best single model). (p.8, §6.1, Table 2) ^aiayn-41

- Transformer (big) achieved 41.8 BLEU on WMT 2014 EN-FR, a new single-model state-of-the-art at less than 1/4 the training cost of the previous state-of-the-art. (p.8, §6.1, Table 2) ^aiayn-42

- Even the Transformer base model surpasses all previously published models and ensembles on EN-DE, at a fraction of their training cost. (p.8, §6.1) ^aiayn-43

- Ablation (Table 3, row A): varying number of attention heads while keeping computational cost constant shows optimal quality at h=8 (the base setting). Single-head attention is 0.9 BLEU worse; too many heads also drops quality. (p.9, §6.2, Table 3) ^aiayn-44

- Ablation (Table 3, row B): reducing attention key size d_k hurts model quality. Authors interpret this as evidence that determining compatibility is not easy and a more sophisticated compatibility function than dot product may be beneficial. (p.9, §6.2, Table 3) ^aiayn-45

- Ablation (Table 3, rows C–D): bigger models generally perform better; dropout is helpful for avoiding over-fitting. (p.9, §6.2) ^aiayn-46

- Ablation (Table 3, row E): replacing sinusoidal positional encoding with learned positional embeddings produces nearly identical results, confirming the choice is not critical. (p.9, §6.2) ^aiayn-47

- English constituency parsing test: a 4-layer Transformer with d_model=1024 trained on WSJ Penn Treebank (40K sentences) and semi-supervised on 17M BerkleyParser sentences outperforms all RNN sequence-to-sequence models and most discriminative parsers (WSJ 23 F1 = 92.7 semi-supervised), close to state-of-the-art generative models. (p.9–10, §6.3, Table 4) ^aiayn-48

- Constituency parsing presents specific challenges: output is structurally constrained and significantly longer than input. RNN seq-to-seq models had not attained state-of-the-art in small-data regimes for this task. (p.9, §6.3) ^aiayn-49

- Conclusion summary: Transformer is the first sequence transduction model based entirely on attention, replacing recurrent layers with multi-headed self-attention; faster to train, superior BLEU; plans to extend to non-text modalities and local restricted attention for large inputs. (p.10, §7) ^aiayn-50

- Appendix (Figure 3): Encoder self-attention in layer 5 of 6 shows many attention heads tracking long-distance syntactic dependencies — e.g., many heads attending from the verb "making" to its distant complement "more difficult." (p.13, Appendix) ^aiayn-51

- Appendix (Figure 4): Two attention heads in layer 5 of 6 appear to perform anaphora resolution — for the word "its," heads attend sharply to the antecedent noun. (p.14, Appendix) ^aiayn-52

- Appendix (Figure 5): Two different attention heads from the same encoder self-attention layer exhibit clearly distinct structural behaviors, suggesting heads specialize on different syntactic/semantic tasks. (p.15, Appendix) ^aiayn-53
