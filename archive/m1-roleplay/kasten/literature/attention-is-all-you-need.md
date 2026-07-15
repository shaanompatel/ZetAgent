---
type: literature
source-file: corpus/attention-is-all-you-need.pdf
title: "Attention Is All You Need"
authors: [Vaswani, Shazeer, Parmar, Uszkoreit, Jones, Gomez, Kaiser, Polosukhin]
year: 2017
venue: "NeurIPS 2017 (NIPS)"
ingested: 2026-06-15
status: distilled
---

# Attention Is All You Need — literature notes

Notes appear in document order. Each is atomic-ish, faithful, and carries (a) a page/section anchor and (b) an Obsidian block ID.

## §Abstract / §1 Introduction

- Dominant sequence transduction models are based on complex recurrent or convolutional neural networks with an encoder-decoder structure; the best ones connect encoder and decoder through an attention mechanism. (p.1, §Abstract) ^aiayn-01

- The Transformer is proposed as a new architecture based solely on attention mechanisms, dispensing with recurrence and convolutions entirely. (p.1, §Abstract) ^aiayn-02

- Transformer achieved 28.4 BLEU on WMT 2014 English-to-German, improving over the previous best (including ensembles) by more than 2.0 BLEU. (p.1, §Abstract) ^aiayn-03

- Transformer achieved 41.8 BLEU on WMT 2014 English-to-French after training 3.5 days on 8 GPUs — a new single-model state-of-the-art at a fraction of prior training costs. (p.1, §Abstract) ^aiayn-04

- Recurrent models compute hidden state h_t as a function of h_{t-1} and input at position t, making training inherently sequential and preventing parallelization within a training example. (p.2, §1) ^aiayn-05

- The sequential constraint of recurrence becomes a critical bottleneck at longer sequence lengths, because memory limits batch sizes across examples. (p.2, §1) ^aiayn-06

- Factorization tricks and conditional computation have improved recurrent model efficiency but not removed the fundamental sequential constraint. (p.2, §1) ^aiayn-07

- Attention mechanisms have been used in sequence modeling to allow modeling of dependencies without regard to their distance in input or output sequences, but in nearly all prior cases attention was used in conjunction with a recurrent network, not as a standalone mechanism. (p.2, §1) ^aiayn-08

- The Transformer relies entirely on an attention mechanism to draw global dependencies between input and output, with no recurrence, and can reach state-of-the-art translation quality after as little as twelve hours of training on eight P100 GPUs. (p.2, §1) ^aiayn-09

## §2 Background

- Prior work on reducing sequential computation (Extended Neural GPU, ByteNet, ConvS2S) used convolutional neural networks as building blocks, computing hidden representations in parallel for all positions. However, the number of operations to relate signals from two arbitrary positions grows with distance: linearly for ConvS2S and logarithmically for ByteNet. (p.2, §2) ^aiayn-10

- In the Transformer, the number of operations to relate any two positions is constant, though at the cost of reduced effective resolution due to averaging attention-weighted positions — counteracted by multi-head attention. (p.2, §2) ^aiayn-11

- Self-attention (sometimes called intra-attention) relates different positions of a single sequence to compute a sequence representation. It has been used successfully for reading comprehension, abstractive summarization, textual entailment, and learning task-independent sentence representations. (p.2, §2) ^aiayn-12

- End-to-end memory networks are based on a recurrent attention mechanism instead of sequence-aligned recurrence and have been shown to perform well on simple question answering and language modeling. (p.2, §2) ^aiayn-13

- The Transformer is the first transduction model relying entirely on self-attention to compute representations of its input and output without using any sequence-aligned RNN or convolution. (p.2, §2) ^aiayn-14

## §3.1 Encoder and Decoder Stacks

- The encoder is composed of a stack of N=6 identical layers, each with two sub-layers: (1) a multi-head self-attention mechanism, and (2) a position-wise fully connected feed-forward network. Residual connections are employed around each sub-layer, followed by layer normalization. All sub-layers and the embedding layers produce outputs of dimension d_model = 512. (p.3, §3.1) ^aiayn-15

- The decoder is a stack of N=6 identical layers with three sub-layers: the two in the encoder plus a third that performs multi-head attention over the output of the encoder stack. (p.3, §3.1) ^aiayn-16

- The decoder's self-attention sub-layer is modified with masking to prevent any position from attending to subsequent positions. This masking, combined with the fact that output embeddings are offset by one position, ensures that predictions for position i depend only on known outputs at positions less than i. This is causal (autoregressive) masking. (p.3, §3.1) ^aiayn-17

## §3.2 Attention

- An attention function maps a query and a set of key-value pairs to an output. The output is a weighted sum of the values, where the weight for each value is computed by a compatibility function of the query with the corresponding key. (p.3, §3.2) ^aiayn-18

- Scaled Dot-Product Attention computes attention as: Attention(Q,K,V) = softmax(QK^T / sqrt(d_k)) * V. Queries and keys have dimension d_k; values have dimension d_v. (p.4, §3.2.1) ^aiayn-19

- The two most common attention functions are additive attention (using a feed-forward network with one hidden layer) and dot-product (multiplicative) attention. Dot-product attention without scaling is identical to this work except for the 1/sqrt(d_k) factor. Both have similar theoretical complexity; dot-product is faster and more space-efficient due to optimized matrix multiplication implementations. (p.4, §3.2.1) ^aiayn-20

- For small values of d_k, the two attention mechanisms perform similarly. For large d_k, additive attention outperforms dot-product attention without scaling. The suspected reason: for large d_k, dot products grow large in magnitude, pushing the softmax into regions with extremely small gradients. The fix is to scale by 1/sqrt(d_k). (p.4, §3.2.1) ^aiayn-21

- Multi-head attention linearly projects queries, keys, and values h times with different, learned projections to d_k, d_k, and d_v dimensions respectively, performs attention on each projection in parallel, then concatenates and projects the outputs. This allows the model to jointly attend to information from different representation subspaces at different positions — something a single attention head with averaging cannot do. (p.4-5, §3.2.2) ^aiayn-22

- The Transformer uses h=8 parallel attention heads with d_k = d_v = d_model/h = 64. The reduced per-head dimension keeps total computational cost similar to single-head full-dimensional attention. (p.5, §3.2.2) ^aiayn-23

- Multi-head attention is used in three distinct ways in the Transformer: (1) encoder-decoder attention (queries from decoder, keys and values from encoder output — allows all decoder positions to attend over all encoder positions); (2) encoder self-attention (all keys, values, and queries from previous encoder layer — each position attends to all positions in the previous layer); (3) decoder self-attention with causal masking (each position attends to all positions up to and including itself). (p.5, §3.2.3) ^aiayn-24

## §3.3 Position-wise Feed-Forward Networks

- Each encoder and decoder layer contains a position-wise fully connected feed-forward network (FFN), applied to each position separately and identically. It consists of two linear transformations with a ReLU activation: FFN(x) = max(0, xW_1 + b_1)W_2 + b_2. The inner-layer dimension is d_ff = 2048; input and output dimension is d_model = 512. (p.5, §3.3) ^aiayn-25

- The FFN sub-layer uses the same linear transformations across positions but different parameters across layers. It can alternatively be described as two convolutions with kernel size 1. (p.5, §3.3) ^aiayn-26

## §3.4 Embeddings and Softmax

- Input and output tokens are converted to d_model-dimensional vectors via learned embeddings. The same weight matrix is shared between the two embedding layers and the pre-softmax linear transformation; in the embedding layers, those weights are multiplied by sqrt(d_model). (p.5, §3.4) ^aiayn-27

## §3.5 Positional Encoding

- Since the Transformer has no recurrence and no convolution, positional information must be explicitly injected. Positional encodings are added to the input embeddings at the bottom of the encoder and decoder stacks; they have the same dimension d_model as the embeddings so they can be summed. (p.6, §3.5) ^aiayn-28

- The chosen positional encoding uses sine and cosine functions of different frequencies: PE(pos, 2i) = sin(pos/10000^(2i/d_model)); PE(pos, 2i+1) = cos(pos/10000^(2i/d_model)). The wavelengths form a geometric progression from 2π to 10000·2π. (p.6, §3.5) ^aiayn-29

- The sinusoidal encoding was chosen because it was hypothesized to allow the model to learn to attend by relative positions: for any fixed offset k, PE(pos+k) can be represented as a linear function of PE(pos). (p.6, §3.5) ^aiayn-30

- Learned positional embeddings were also tested and produced nearly identical results. The sinusoidal version was chosen because it may allow extrapolation to sequence lengths longer than those seen during training. (p.6, §3.5) ^aiayn-31

## §4 Why Self-Attention

- Three desiderata motivate self-attention: (1) total computational complexity per layer, (2) amount of computation that can be parallelized (measured by minimum sequential operations), (3) path length between long-range dependencies. Shorter paths between positions make it easier to learn long-range dependencies. (p.6, §4) ^aiayn-32

- Self-attention layers connect all positions in O(1) sequential operations and have O(n^2 · d) complexity per layer, while recurrent layers have O(n) sequential operations and O(n · d^2) complexity. Convolutional layers have O(1) sequential operations but O(k · n · d^2) complexity and O(log_k(n)) maximum path length. (p.6-7, §4; Table 1) ^aiayn-33

- Self-attention is faster than recurrence when the sequence length n is smaller than the representation dimensionality d, which is typically true for sentence representations with word-piece or byte-pair encodings. (p.7, §4) ^aiayn-34

- For very long sequences, self-attention can be restricted to a neighborhood of size r around each output position, improving complexity to O(r · n · d) per layer but increasing maximum path length to O(n/r). The paper notes this as future work. (p.7, §4) ^aiayn-35

- A single convolutional layer with kernel width k < n does not connect all input-output pairs; a stack of O(n/k) convolutional layers is needed for contiguous kernels, or O(log_k(n)) for dilated convolutions. Separable convolutions reduce cost to O(k·n·d + n·d^2), but even with k=n this equals the cost of a self-attention layer plus a feed-forward layer. (p.7, §4) ^aiayn-36

- As a side benefit, self-attention may yield more interpretable models: individual attention heads appear to learn to perform different tasks, and many appear to exhibit behavior related to the syntactic and semantic structure of sentences. (p.7, §4) ^aiayn-37

## §5 Training

- Training data: WMT 2014 English-German (4.5M sentence pairs, shared source-target vocabulary of ~37,000 tokens using byte-pair encoding). WMT 2014 English-French (36M sentences, 32,000 word-piece vocabulary). Batching by approximate sequence length; each batch ~25,000 source and target tokens. (p.7, §5.1) ^aiayn-38

- Hardware: 8 NVIDIA P100 GPUs. Base model: 0.4 seconds/step, 100,000 steps (~12 hours). Big model: 1.0 second/step, 300,000 steps (3.5 days). (p.7, §5.2) ^aiayn-39

- Optimizer: Adam with β_1=0.9, β_2=0.98, ε=10^{-9}. Learning rate schedule: increase linearly for warmup_steps=4000 steps, then decrease proportionally to inverse square root of step number. Formula: lrate = d_model^{-0.5} · min(step_num^{-0.5}, step_num · warmup_steps^{-1.5}). (p.7, §5.3) ^aiayn-40

- Regularization: (1) Residual dropout applied to the output of each sub-layer before the residual addition and normalization, and to embedding+positional encoding sums in encoder and decoder stacks; P_drop = 0.1 for base model. (2) Label smoothing with ε_ls = 0.1 — hurts perplexity but improves accuracy and BLEU. (p.8, §5.4) ^aiayn-41

## §6 Results

- On WMT 2014 EN-DE, the big Transformer achieves 28.4 BLEU, more than 2.0 BLEU better than all previously reported models including ensembles, at a fraction of the training cost. Even the base model surpasses all previously published single models and ensembles. (p.8, §6.1) ^aiayn-42

- On WMT 2014 EN-FR, the big Transformer achieves 41.8 BLEU, outperforming all previously published single models, at less than 1/4 the training cost of the previous state-of-the-art. (p.8, §6.1) ^aiayn-43

- Checkpoint averaging was used: last 5 checkpoints for base models, last 20 for big models, written at 10-minute intervals. Beam search with beam size 4 and length penalty α=0.6 was used at inference time. (p.8, §6.1) ^aiayn-44

- Ablation study (Table 3, §6.2): Varying number of attention heads h from 1 to 32 (keeping computation constant) shows that both single-head and too-many-head configurations are worse than h=8. (p.8-9, §6.2) ^aiayn-45

- Ablation: Reducing attention key size d_k hurts model quality, suggesting that determining compatibility is not easy and that a more sophisticated compatibility function than dot product may be beneficial. (p.9, §6.2) ^aiayn-46

- Ablation: Bigger models are better (rows C and D); dropout is very helpful in avoiding over-fitting. (p.9, §6.2) ^aiayn-47

- Ablation: Replacing sinusoidal positional encoding with learned positional embeddings produces nearly identical results (Table 3, row E). (p.9, §6.2) ^aiayn-48

- English constituency parsing (§6.3): a 4-layer Transformer with d_model=1024 trained on WSJ Penn Treebank (~40K sentences) outperforms most previously reported models despite its lack of task-specific tuning. In semi-supervised setting (using larger corpora), it achieves 92.7 F1 on WSJ section 23. (p.9, §6.3) ^aiayn-49

- The Transformer generalizes well to tasks with strong structural output constraints and outputs much longer than inputs (constituency parsing), where RNN seq-to-seq models have not attained state-of-the-art results in small-data regimes. (p.9, §6.3) ^aiayn-50

## §Appendix — Attention Visualizations

- Attention visualizations show that individual heads in layer 5 of 6 of the encoder attend to long-distance dependencies (e.g., the verb 'making' attending to complete the phrase 'making...more difficult'), suggesting heads capture syntactic long-range relationships. (p.13, Appendix) ^aiayn-51

- Two heads in layer 5 of 6 are apparently involved in anaphora resolution (e.g., the word 'its' attending sharply to the correct antecedent 'Law' and 'application'). (p.14, Appendix) ^aiayn-52

- Different heads from the encoder self-attention at layer 5 of 6 exhibit behaviours related to sentence structure: one head attends broadly across many tokens (global), another attends with strong locality patterns. Heads clearly learned to perform different tasks. (p.15, Appendix) ^aiayn-53
