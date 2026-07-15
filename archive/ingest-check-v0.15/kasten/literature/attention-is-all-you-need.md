---
type: literature
source-file: corpus/attention-is-all-you-need.pdf
title: "Attention Is All You Need"
authors: [Vaswani, Shazeer, Parmar, Uszkoreit, Jones, Gomez, Kaiser, Polosukhin]
year: 2017
ingested: 2026-07-08
status: pass1
---

# Attention Is All You Need — literature notes

## Abstract and Motivation (p.1)

- Dominant sequence transduction models use encoder-decoder architectures with recurrence (RNNs) or convolution (CNNs). (p.1, abstract) ^aiayn-00
- Self-attention mechanisms can compute representations relating different positions in a single sequence without recurrence or convolution. (p.1, abstract) ^aiayn-01
- The Transformer model relies entirely on self-attention, dispensing with recurrence and convolution altogether. (p.1, abstract) ^aiayn-02
- Transformer achieves state-of-the-art BLEU of 28.4 on WMT 2014 English-German and 41.0 on English-French, requiring significantly less training time than prior models. (p.1, abstract) ^aiayn-03
  > prediction: This performance jump suggests attention is a fundamentally more efficient primitive than recurrence for sequence modeling. Will see if this holds across tasks. ^aiayn-04

## §1 Introduction (p.2)

- Recurrent neural networks (RNNs, LSTMs, GRUs) are the baseline approach for sequence transduction tasks like machine translation. (p.2, §1) ^aiayn-05
- Recurrent models factor computation along symbol positions: hidden state h_t depends on previous h_{t-1} and input at position t, inherently sequential in nature. (p.2, §1) ^aiayn-06
- Sequential computation prevents parallelization within training examples; this becomes a memory constraint at longer sequence lengths. (p.2, §1) ^aiayn-07
  > question: Can they quantify this memory constraint? Is it the fundamental blocker preventing longer training sequences? ^aiayn-08
- Attention mechanisms have become integral to sequence modeling, allowing modeling of dependencies without regard to distance in the input sequence. (p.2, §1) ^aiayn-09
- Most attention mechanisms are used *in conjunction with* recurrence, not as a replacement for it (few exceptions noted). (p.2, §1) ^aiayn-10
- Transformer is the first sequence transduction model based entirely on self-attention, with no recurrence or convolution. (p.2, §1) ^aiayn-11

## §2 Background (p.2)

- Extended neural GPU, ByteNet, Conv2S — these models use CNNs as basic building blocks for parallel sequence processing. (p.2, §2) ^aiayn-12
- CNN advantage over RNN: reduced sequential operations at early layers, better parallelization. CNN disadvantage: effective receptive field grows logarithmically with sequence distance (harder to learn long-range dependencies). (p.2, §2) ^aiayn-13
- Self-attention (also called intra-attention) relates different positions of a single sequence. (p.2, §2) ^aiayn-14
- Self-attention successfully applied to reading comprehension, abstractive summarization, textual entailment, and learning task-independent sentence representations. (p.2, §2) ^aiayn-15
- End-to-end memory networks use recurrent attention but rely on recurrence (not pure attention). (p.2, §2) ^aiayn-16
  > connection: The paper is positioning self-attention as the missing link that allows pure attention without recurrence. Previous uses of attention always needed recurrence as backbone. ^aiayn-17

## §3.1 Encoder and Decoder Stacks (p.3)

- Encoder: stack of N=6 identical layers; each has two sub-layers: multi-head self-attention mechanism and a position-wise fully-connected feed-forward network. (p.3, §3.1) ^aiayn-18
- Decoder: also N=6 identical layers; adds a third sub-layer performing multi-head attention over encoder output, similar to encoder-decoder attention in sequence-to-sequence models. (p.3, §3.1) ^aiayn-19
- Self-attention in decoder modified with masking to prevent leftward information flow, ensuring predictions depend only on known outputs (causal masking). (p.3, §3.1) ^aiayn-20
- Residual connections around each sub-layer, followed by layer normalization. (p.3, §3.1) ^aiayn-21
- All sub-layers produce outputs of dimension d_model = 512. (p.3, §3.1) ^aiayn-22

## §3.2 Attention Mechanism (p.3-5)

- Attention function: maps query and set of key-value pairs to output (weighted sum of values, weights computed by query-key compatibility function). (p.3, §3.2) ^aiayn-23
- Scaled Dot-Product Attention: queries and keys of dimension d_k, values of dimension d_v; dot product of query with all keys, divide by √d_k, apply softmax to obtain weights. (p.4, §3.2.1) ^aiayn-24
  > question: Why divide by √d_k specifically? Is it just variance normalization or is there something special about this scaling? ^aiayn-25
  > agent inference: The √d_k scaling suggests dot-product similarity has a variance problem at scale. The paper says dot products grow large when d_k is large, pushing softmax into regions with tiny gradients. ^aiayn-26
- Two most common attention functions: additive attention (with feed-forward network computing compatibility) and dot-product attention. Dot-product is faster and more space-efficient in practice despite similar theoretical complexity. (p.4, §3.2.1) ^aiayn-27
- For large d_k, additive attention outperforms dot-product without scaling; dot-product suffers from large magnitude dot products pushing softmax into regions with extremely small gradients. (p.4, §3.2.1) ^aiayn-28
  > agent inference: This is evidence that dot-product similarity is fragile as a compatibility function—it needs the √d_k patch specifically to work at scale. ^aiayn-29
- Attention(Q, K, V) = softmax(QK^T / √d_k)V (p.4, §3.2.1) ^aiayn-30
- Multi-Head Attention: instead of single attention with d_model-dimensional keys/values/queries, linearly project queries, keys, values h times with different learned projections; perform attention in parallel on each; concatenate and project result. (p.4-5, §3.2.2) ^aiayn-31
- h=8 parallel attention layers (heads); d_k = d_v = d_model/h = 64. Due to reduced dimension per head, total computational cost similar to single-head full-dimension attention. (p.5, §3.2.2) ^aiayn-32
  > connection: Multi-head attention trades dimensionality (each head sees lower-d subspace) for parallel computation, allowing joint attention to different representation subspaces. ^aiayn-33
- Three uses of multi-head attention in Transformer: (1) encoder-decoder attention (queries from decoder, keys/values from encoder output); (2) self-attention in encoder (all three from encoder layer); (3) self-attention in decoder with masking. (p.5, §3.2.3) ^aiayn-34

## §3.3 Position-wise Feed-Forward Networks (p.5)

- Each encoder/decoder layer contains fully-connected feed-forward network applied to each position separately and identically. (p.5, §3.3) ^aiayn-35
- FFN(x) = max(0, xW_1 + b_1)W_2 + b_2 (two linear transformations with ReLU activation). (p.5, §3.3) ^aiayn-36
- Inner layer has dimensionality d_ff = 2048, output layer d_model = 512. Equivalent to two convolutions with kernel size 1. (p.5, §3.3) ^aiayn-37

## §3.4 Embeddings and Softmax (p.5)

- Learned embeddings to convert input and output tokens to vectors of dimension d_model. (p.5, §3.4) ^aiayn-38
- Pre-softmax linear transformation and softmax to convert decoder output to predicted next-token probabilities. (p.5, §3.4) ^aiayn-39
- Embeddings and pre-softmax linear transformation share the same weight matrix (standard technique). Weights are scaled by √d_model. (p.5, §3.4) ^aiayn-40

## §3.5 Positional Encoding (p.5-6)

- No recurrence or convolution means model has no inherent sense of token position; must inject positional information. (p.5, §3.5) ^aiayn-41
- Positional encodings: sinusoidal functions of different frequencies added to embeddings at bottom of encoder/decoder stacks. (p.5, §3.5) ^aiayn-42
- PE_{pos,2i} = sin(pos/10000^{2i/d_model}); PE_{pos,2i+1} = cos(pos/10000^{2i/d_model}) (p.6, §3.5) ^aiayn-43
  > agent inference: Sinusoidal encodings have wavelengths forming a geometric progression, allowing model to potentially learn to attend by relative position. ^aiayn-44
- Sinusoidal version chosen because it allows model to extrapolate to longer sequences than those encountered during training. Experimented with learned embeddings; both produced nearly identical results; chose sinusoidal because it may allow extrapolation. (p.6, §3.5) ^aiayn-45

## §4 Why Self-Attention (p.6-7)

- Three key advantages of self-attention layers compared to recurrent layers: (1) computational complexity per layer O(n²·d) vs O(n·d²) for recurrence; (2) amount of computation parallelizable O(1) sequential ops vs O(n); (3) path length between distant positions O(1) vs O(n). (p.6, Table 1) ^aiayn-46
- Long-range dependencies critical for sequence transduction; path length between forward/backward signals in network affects learning ability; shorter paths generally aid learning. (p.6, §4) ^aiayn-47
- Self-attention connects all positions with O(1) sequential operations vs recurrence requiring O(n). Convolutional layers require O(n/k) layers to connect distant positions. (p.6-7, §4) ^aiayn-48
  > agent inference: Path length is a structural proxy for difficulty learning long-range dependencies. Self-attention eliminates this problem entirely. ^aiayn-49
- Restricted self-attention (attending only to neighborhood of size r around each position) could be more efficient; would increase path length to O(n/r). (p.7, §4) ^aiayn-50
- As benefit, self-attention produces more interpretable models; attention distributions show different syntactic and semantic behavior. Individual heads learn to attend to different linguistic patterns. (p.7, §4) ^aiayn-51

## §5.1-5.2 Training Setup (p.7)

- Trained on WMT 2014 English-German dataset: 4.5M sentence pairs; tokens encoded via byte-pair encoding with 37K shared source-target vocabulary. (p.7, §5.1) ^aiayn-52
- WMT 2014 English-French: 36M sentences, 32K word-piece vocabulary. (p.7, §5.1) ^aiayn-53
- Training batches: sentence pairs grouped by approximate length; each contains ~25K source tokens and ~25K target tokens. (p.7, §5.1) ^aiayn-54
- Trained on one machine with 8 NVIDIA P100 GPUs; base models ~0.4 seconds per training step, 100K steps (~12 hours); big models 1.0 seconds per step, 300K steps (3.5 days). (p.7, §5.2) ^aiayn-55

## §5.3-5.4 Optimizer, Regularization (p.7)

- Adam optimizer with β₁=0.9, β₂=0.98, ε=10⁻⁹. Learning rate varied over course of training according to lrate = d_model^{-0.5} · min(step_num^{-0.5}, step_num·warmup_steps^{-1.5}); warmup_steps=4000. (p.7, §5.3) ^aiayn-56
  > agent inference: This learning rate schedule increases linearly for first 4000 steps, then decreases proportionally to inverse square root of step number. The warmup likely allows stable initial learning. ^aiayn-57
- Three regularization techniques: (1) residual dropout (rate 0.1) applied after each sub-layer before layer norm; (2) label smoothing (value ε_{ls}=0.1) which hurts perplexity but improves BLEU and accuracy; (3) autoregressive decoding uses beam search (beam size 4, length penalty α=0.6). (p.7-8, §5.4) ^aiayn-58

## §6.1 Machine Translation Results (p.8)

- WMT 2014 English-German: Transformer (big) achieves BLEU 28.4, surpassing previous best (including ensemble) by >2.0 BLEU; base model achieves 27.3. Configuration of big model hidden in table footnote. (p.8, Table 2) ^aiayn-59
  > note: Table 2 shows Transformer achieves this at 3.3×10^18 FLOPs (much lower than comparable models). ^aiayn-60
- WMT 2014 English-French: Transformer (big) achieves 41.0 BLEU, surpassing all previously published single models by >1/4 training cost of previous state-of-the-art. (p.8, §6.1) ^aiayn-61
- For inference, averaged last 5 checkpoints (standard technique). For big models, beam search with beam size 4, length penalty; base models simpler averaging. (p.8, §6.1) ^aiayn-62

## §6.2 Ablations (p.8-9)

- Table 3 ablations on English-German development set (newstest2013). (p.8-9, §6.2) ^aiayn-63
- Varying number of attention heads: 0.9 BLEU worse with single head than base setting (8 heads). Quality drops off with too many heads (16 or 32 heads also worse). (p.9, Table 3 row A) ^aiayn-64
- Reducing attention key size d_k hurts model quality substantially. (p.9, Table 3 row B) ^aiayn-65
  > agent inference: This confirms that dot-product similarity needs careful dimensionality tuning; reducing d_k may exacerbate the softmax saturation problem or reduce representational capacity. ^aiayn-66
- Bigger models are better and dropout very helpful in avoiding overfitting. (p.9, Table 3 rows C, D) ^aiayn-67
- Replacing sinusoidal positional encoding with learned embeddings produces nearly identical results (Table 3 row E); sinusoidal version chosen to allow extrapolation to longer sequences. (p.9, Table 3 row E) ^aiayn-68

## §6.3 Constituency Parsing (p.9)

- Evaluated Transformer on English constituency parsing (different task: structural constraints, no beam search). (p.9, §6.3) ^aiayn-69
- Trained 4-layer Transformer with d_model=1024 on Wall Street Journal (WSJ) Penn Treebank; also semi-supervised with larger corpus. (p.9, §6.3) ^aiayn-70
- Transformer achieves 91.3 F1 (Table 4, 4-layer), competitive with state-of-the-art on WSJ; outperforms previous RNN models significantly with only WSJ training. (p.9, Table 4) ^aiayn-71
  > connection: Generalization to a very different task (parsing vs. translation) with minimal architectural tuning suggests attention-based architecture has broad applicability. ^aiayn-72

## §7 Conclusion (p.10)

- Transformer is first sequence transduction model based entirely on self-attention, removing recurrence and convolution. (p.10, §7) ^aiayn-73
- Can train significantly faster than recurrent or convolutional architectures; achieves new state-of-the-art on translation tasks at fraction of previous training cost. (p.10, §7) ^aiayn-74
- Future work: extend attention-based models to other tasks (images, audio, video), investigate local restricted attention, make generation less sequential. (p.10, §7) ^aiayn-75
- Code released on GitHub. (p.10, §7) ^aiayn-76
