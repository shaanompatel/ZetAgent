---
type: literature
source-file: corpus/attention-is-all-you-need.pdf
title: "Attention Is All You Need"
authors: [Vaswani, Shazeer, Parmar, Uszkoreit, Jones, Gomez, Kaiser, Polosukhin]
year: 2017
venue: "NeurIPS 2017"
ingested: 2026-06-12
status: distilled
---

# Attention Is All You Need — literature notes

Notes appear in document order. Each is atomic-ish, faithful, and carries (a) a page/section anchor and (b) an Obsidian block ID for inbound links from zettels.

## Pass 0 sketch (structural skim)

Main claim: the Transformer replaces recurrence and convolution entirely with attention mechanisms; achieves better BLEU on translation with less training compute. Core mechanisms: scaled dot-product attention, multi-head attention, positional encoding. Key analyses: path-length and parallelism comparisons vs. RNNs/CNNs. Results on machine translation and constituency parsing.

---

## Pass 1 — close read

- Dominant sequence transduction models at the time relied on complex recurrent or convolutional networks, often with encoder-decoder structure and attention layered on top. (p.1, §Abstract) ^aiayn-01

- Recurrent models compute hidden state h_t as a function of h_{t-1} and input at position t; this sequential dependency prevents parallelization within training examples, which becomes critical at long sequence lengths. (p.2, §1) ^aiayn-02

- Memory constraints in RNNs also limit batching across examples at long sequence lengths. (p.2, §1) ^aiayn-03

- Attention mechanisms had been used in conjunction with recurrent networks to model dependencies regardless of distance; the Transformer is the first model to rely solely on attention without any recurrence or convolution. (p.2, §1 and §2) ^aiayn-04

- The Transformer achieves new state-of-the-art on English-to-German translation (28.4 BLEU) improving over the best prior result (including ensembles) by more than 2 BLEU, after training for 3.5 days on 8 P100 GPUs. (p.1, §Abstract) ^aiayn-05

- The Transformer achieves 41.8 BLEU on English-to-French after 3.5 days training, a new single-model state-of-the-art at a fraction (roughly 1/4) of the training cost of the previous best. (p.1, §Abstract) ^aiayn-06

- Prior work (Extended Neural GPU, ByteNet, ConvS2S) used convolutional networks to compute hidden representations in parallel; their path length between distant positions grows linearly (ConvS2S) or logarithmically (ByteNet) with distance, making long-range dependency learning harder. (p.2, §2) ^aiayn-07

- Self-attention (intra-attention) relates different positions within a single sequence to compute a representation; it had been used in reading comprehension, abstractive summarization, textual entailment, and task-independent sentence representations. (p.2, §2) ^aiayn-08

- End-to-end memory networks use recurrent attention rather than sequence-aligned recurrence and perform well on question answering and language modeling. (p.2, §2) ^aiayn-09

- The encoder maps an input sequence (x_1, ..., x_n) to continuous representations z = (z_1, ..., z_n); the decoder generates an output sequence (y_1, ..., y_m) one element at a time, auto-regressively. (p.2, §3) ^aiayn-10

- The Transformer encoder is N=6 identical layers, each with two sub-layers: (1) multi-head self-attention, (2) position-wise fully connected feed-forward network; residual connection and layer normalization around each. (p.3, §3.1) ^aiayn-11

- All encoder sub-layers and embedding layers produce outputs of d_model = 512. (p.3, §3.1) ^aiayn-12

- The Transformer decoder is also N=6 identical layers; it adds a third sub-layer performing multi-head attention over the encoder output; it also modifies the self-attention sub-layer with masking to prevent positions from attending to subsequent positions (causal masking). (p.3, §3.1) ^aiayn-13

- An attention function maps a query and a set of key-value pairs to an output; the output is a weighted sum of values, where the weight for each value is determined by a compatibility function of the query with the corresponding key. (p.3, §3.2) ^aiayn-14

- Scaled Dot-Product Attention: compute dot products of query with all keys, divide by sqrt(d_k), apply softmax to get weights on values. Formula: Attention(Q,K,V) = softmax(QK^T / sqrt(d_k)) V. (p.4, §3.2.1) ^aiayn-15

- The two most common attention functions are additive attention (uses a feed-forward network with one hidden layer) and dot-product (multiplicative) attention; dot-product is faster and more space-efficient due to optimized matrix multiplication. (p.4, §3.2.1) ^aiayn-16

- For small d_k, additive and dot-product attention perform similarly; for large d_k, dot-product attention degrades without scaling because dot products grow large in magnitude, pushing softmax into regions of very small gradient. (p.4, §3.2.1) ^aiayn-17

- The scaling factor 1/sqrt(d_k) is used to counteract the gradient-saturation problem at large d_k; this is the only modification from standard dot-product attention. (p.4, §3.2.1) ^aiayn-18

- Footnote: for q and k components drawn independently with mean 0 and variance 1, q·k has mean 0 and variance d_k — explaining why large d_k causes large magnitude dot products. (p.4, §3.2.1 footnote) ^aiayn-19

- Multi-Head Attention: instead of a single attention function with d_model-dimensional queries/keys/values, linearly project h times with different learned projections to d_k, d_k, d_v dimensions respectively; run attention in parallel on each; concatenate and project. (p.4, §3.2.2) ^aiayn-20

- Formula: MultiHead(Q,K,V) = Concat(head_1,...,head_h) W^O where head_i = Attention(Q W_i^Q, K W_i^K, V W_i^V). (p.4-5, §3.2.2) ^aiayn-21

- Multi-head attention allows the model to jointly attend to information from different representation subspaces at different positions; single-head attention suppresses this because averaging inhibits it. (p.5, §3.2.2) ^aiayn-22

- In the paper's model: h=8 parallel heads; d_k = d_v = d_model / h = 64; total computational cost is similar to single-head attention with full dimensionality because of the reduced per-head dimension. (p.5, §3.2.2) ^aiayn-23

- The Transformer uses multi-head attention in three distinct roles: (1) encoder-decoder attention (queries from decoder, keys/values from encoder), (2) encoder self-attention (each encoder position attends to all positions in previous encoder layer), (3) decoder self-attention with causal masking. (p.5, §3.2.3) ^aiayn-24

- Position-wise Feed-Forward Networks: each layer in encoder and decoder contains a fully connected FFN applied identically and separately to each position; consists of two linear transformations with a ReLU between: FFN(x) = max(0, xW_1 + b_1)W_2 + b_2. (p.5, §3.3) ^aiayn-25

- FFN inner-layer dimensionality d_ff = 2048; another way to describe FFN is as two convolutions with kernel size 1 (convolutions that share weights across positions). (p.5, §3.3) ^aiayn-26

- Learned embeddings convert input and output tokens to vectors of dimension d_model; the same weight matrix is shared between the two embedding layers and the pre-softmax linear transformation. (p.5, §3.4) ^aiayn-27

- In the embedding layers, the weights are multiplied by sqrt(d_model). (p.5, §3.4) ^aiayn-28

- Since the model contains no recurrence or convolution, positional information must be injected explicitly; positional encodings are added to input embeddings at the bottom of encoder and decoder stacks. (p.6, §3.5) ^aiayn-29

- Positional encoding uses sine and cosine functions of different frequencies: PE_{(pos,2i)} = sin(pos/10000^{2i/d_model}), PE_{(pos,2i+1)} = cos(pos/10000^{2i/d_model}). (p.6, §3.5) ^aiayn-30

- The sinusoidal form was chosen because it may allow the model to extrapolate to sequence lengths longer than those seen during training; it also hypothetically allows the model to learn to attend by relative position (PE_{pos+k} is a linear function of PE_{pos}). (p.6, §3.5) ^aiayn-31

- Learned positional embeddings were also tried; they produced nearly identical results (Table 3 row E); the sinusoidal version was chosen for potential extrapolation advantage. (p.6, §3.5) ^aiayn-32

- Motivation for self-attention: three desiderata — (1) total computational complexity per layer, (2) amount of computation parallelizable, (3) path length between long-range dependencies. (p.6, §4) ^aiayn-33

- Table 1 comparison: self-attention layer has O(n^2 * d) complexity per layer, O(1) sequential operations, O(1) maximum path length. Recurrent layer: O(n * d^2) complexity, O(n) sequential ops, O(n) max path length. Convolutional: O(k * n * d^2) complexity, O(1) sequential ops, O(log_k(n)) max path length. (p.6, §4) ^aiayn-34

- Self-attention connects all positions in a constant number of sequentially executed operations; recurrence requires O(n) sequential operations — the fundamental difference in parallelism. (p.6-7, §4) ^aiayn-35

- For sequence length n smaller than representation dimensionality d (the common case with word-piece and byte-pair representations in machine translation), self-attention is faster per layer than recurrent layers. (p.7, §4) ^aiayn-36

- Restricted self-attention: for very long sequences, attention could be limited to a neighborhood of size r around each position, increasing max path length to O(n/r) but reducing per-layer complexity to O(r * n * d). (p.7, §4) ^aiayn-37

- Self-attention could yield more interpretable models: individual attention heads appear to learn different tasks (syntactic and semantic structure); attention visualizations in the appendix show this. (p.7, §4) ^aiayn-38

- Training data: WMT 2014 English-German (~4.5M sentence pairs, shared BPE vocab of 37K tokens); WMT 2014 English-French (~36M sentences, 32K word-piece vocab). Sentence pairs batched by approximate sequence length; ~25K source and 25K target tokens per batch. (p.7, §5.1) ^aiayn-39

- Hardware: 8 NVIDIA P100 GPUs; base model training steps: 100K steps, ~12 hours (0.4s/step); big model: 300K steps, ~3.5 days (1.0s/step). (p.7, §5.2) ^aiayn-40

- Optimizer: Adam with beta_1=0.9, beta_2=0.98, eps=10^{-9}; learning rate schedule increases linearly for warmup_steps=4000 steps then decays proportionally to inverse square root of step number. (p.7, §5.3) ^aiayn-41

- Three types of regularization: (1) Residual dropout applied to output of each sub-layer before add+norm, and to embedding+positional encoding sums; P_drop=0.1 for base model. (p.8, §5.4) ^aiayn-42

- Label smoothing with epsilon_ls=0.1 was used; it hurts perplexity but improves accuracy and BLEU. (p.8, §5.4) ^aiayn-43

- Results: Transformer (big) achieves 28.4 BLEU on EN-DE, beating previous best (including ensembles) by >2 BLEU; training cost 3.3 * 10^18 FLOPs vs. 1.8 * 10^20 for GNMT+RL ensemble (roughly 50x cheaper). (p.8, §6.1, Table 2) ^aiayn-44

- Results: Transformer (big) achieves 41.8 BLEU on EN-FR at 2.3 * 10^19 FLOPs; previous best single-model was 41.0 at 1/4 the training cost of the best ensemble. (p.8, §6.1) ^aiayn-45

- For base models, checkpoint averaging (last 5 at 10-min intervals) was used; big models averaged last 20 checkpoints. Beam search with beam size 4, length penalty alpha=0.6. (p.8, §6.1) ^aiayn-46

- Ablation experiments (Table 3): varying number of heads while keeping total attention compute constant shows 8 heads is better than 1 or 32 — both too few and too many heads hurt quality. (p.9, §6.2) ^aiayn-47

- Ablation: reducing attention key size d_k hurts quality; this suggests determining compatibility is not easy and a more sophisticated compatibility function than dot product may help. (p.9, §6.2) ^aiayn-48

- Ablation: bigger models are better; dropout is important for avoiding overfitting (rows C and D of Table 3). (p.9, §6.2) ^aiayn-49

- Ablation: label smoothing contributes to BLEU gain even though it hurts perplexity. (p.8, §5.4 and Table 3 row D) ^aiayn-50

- Constituency parsing: Transformer (4 layers, d_model=1024) trained on WSJ Penn Treebank (~40K sentences) and semi-supervised setting (17M sentences from BerkleyParser + high-confidence corpora); vocabulary 16K (WSJ only) or 32K (semi-supervised). (p.9, §6.3) ^aiayn-51

- Constituency parsing results: Transformer in semi-supervised setting achieves 92.7 F1, outperforming all previously reported models except Recurrent Neural Network Grammar (93.3) and the multi-task model (93.0); performs well despite no task-specific tuning. (p.10, §6.3, Table 4) ^aiayn-52

- Transformer outperforms BerkeleyParser even when training only on the 40K WSJ sentences. (p.10, §6.3) ^aiayn-53

- Conclusion states the Transformer is the first sequence transduction model relying entirely on attention, replacing recurrent layers with multi-headed self-attention; future plans include extending to image, audio, and video modalities and local/restricted attention for large inputs. (p.10, §7) ^aiayn-54

## Pass 1b — recall sweep

- A single convolutional layer with kernel width k < n does not connect all input-output position pairs; connecting requires O(n/k) layers (contiguous) or O(log_k(n)) layers (dilated); convolutions are more expensive than recurrent layers by factor k (separable convolutions reduce this). (p.7, §4) ^aiayn-55

- The encoder's causal masking strategy in the decoder implements it by setting illegal positions to -infinity in the softmax input, effectively zeroing their attention weights. (p.5, §3.2.3) ^aiayn-56

- The model shares the same weight matrix across input embedding, output embedding, and pre-softmax linear transformation; in embedding layers these weights are scaled by sqrt(d_model). (p.5, §3.4) ^aiayn-57

- Single-head attention at d_model dimensions is similar in total computational cost to h-head attention with d_k=d_v=d_model/h because the reduced per-head dimension exactly compensates for the h parallel computations. (p.5, §3.2.2) ^aiayn-58

- Attention visualization (Figure 3): attention heads in encoder layer 5 of 6 follow long-distance syntactic dependencies (e.g., verb "making" and its complement "more difficult"). (p.13, appendix figure 3) ^aiayn-59

- Attention visualization (Figure 4): attention heads appear to perform anaphora resolution (e.g., "its" attending strongly to "application" and "Law"). (p.14, appendix figure 4) ^aiayn-60

- Attention visualization (Figure 5): different attention heads exhibit behaviors related to sentence structure; they appear to learn different tasks. (p.15, appendix figure 5) ^aiayn-61

- The paper notes that the choice of sinusoidal positional encoding vs. learned positional embeddings produced nearly identical BLEU and perplexity (Table 3, row E: both 4.92 PPL, 25.7 BLEU). (p.6, §3.5 and Table 3) ^aiayn-62

- The paper hedges on whether dot-product is the optimal compatibility function: the ablation showing that reducing d_k hurts quality "suggests that determining compatibility is not easy and that a more sophisticated compatibility function than dot product may be beneficial." (p.9, §6.2) ^aiayn-63
