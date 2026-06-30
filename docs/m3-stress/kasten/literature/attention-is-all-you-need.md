---
type: literature
source-file: corpus/attention-is-all-you-need.pdf
title: "Attention Is All You Need"
authors: [Vaswani, Shazeer, Parmar, Uszkoreit, Jones, Gomez, Kaiser, Polosukhin]
year: 2017
ingested: 2026-06-22
status: distilled
---

# Attention Is All You Need — literature notes

Notes follow the document, grouped by region. **Source notes** (plain bullets) restate what the document says and carry a page/section anchor + block ID. **Reader notes** (`> <tag>:` blockquote asides) are the agent's own thinking and carry a block ID; an anchor only when a span prompted them.

## Abstract + §1 Introduction (p.1–2)

- Dominant sequence transduction models rely on recurrent or convolutional networks, typically with an encoder-decoder structure, often connected through attention. (p.1, Abstract) ^aiayn-01
- The Transformer proposes to eliminate recurrence and convolutions entirely, relying solely on attention mechanisms to model dependencies between input and output. (p.1, Abstract) ^aiayn-02
- Recurrent models compute along symbol positions sequentially: hidden state h_t is a function of h_{t-1} and the current input, which inherently precludes parallelization within training examples. (p.2, §1) ^aiayn-03
- The sequential constraint becomes a bottleneck at longer sequences, since memory limits prevent batching across examples. (p.2, §1) ^aiayn-04
- Attention mechanisms already appear in state-of-the-art sequence models, but nearly always in conjunction with recurrence — not as the sole mechanism. (p.2, §1) ^aiayn-05

> comment: The whole framing of §1 positions recurrence as an architectural tax: it forces sequential computation, which blocks parallelism. The paper's answer is not to optimize around this tax but to eliminate the source. That's a stronger move than it might first appear — it's not an efficiency fix, it's a claim that the sequential architectural assumption was wrong from the start. ^aiayn-06

> question: If recurrence encodes temporal order implicitly through state, and attention doesn't, what does the Transformer actually "know" about order? The abstract promises an answer with positional encodings — I should check how satisfying that answer is when I get there. ^aiayn-07

## §2 Background (p.2)

- Extended Neural GPU, ByteNet, and ConvS2S use convolutional networks as building blocks; in these, the number of operations to relate signals from distant positions grows with distance (linearly for ConvS2S, logarithmically for ByteNet). (p.2, §2) ^aiayn-08
- Self-attention (intra-attention) relates different positions within a single sequence to produce a representation of that sequence; it has been used successfully in reading comprehension, summarization, entailment, and sentence representation. (p.2, §2) ^aiayn-09
- The Transformer is the first transduction model relying entirely on self-attention for input/output representations, without sequence-aligned recurrence or convolution. (p.2, §2) ^aiayn-10

> connection: The motivation for self-attention as "constant-hop path length" is structurally identical to dilated convolutions' logarithmic-path argument — both are trying to solve the long-range dependency problem but from different premises. Self-attention takes the more radical route: no locality at all. ^aiayn-11

## §3.1 Encoder and Decoder Stacks (p.3)

- The encoder is a stack of N=6 identical layers, each with two sub-layers: (1) multi-head self-attention and (2) a position-wise feed-forward network. Residual connections wrap each sub-layer, followed by layer normalization: output = LayerNorm(x + Sublayer(x)). (p.3, §3.1) ^aiayn-12
- To enable residual connections uniformly, all sub-layers and embedding layers produce output of dimension d_model = 512. (p.3, §3.1) ^aiayn-13
- The decoder adds a third sub-layer performing multi-head attention over the encoder output ("encoder-decoder attention"). It also modifies the self-attention sub-layer with masking: positions can only attend to earlier positions, preserving the auto-regressive property. Output embeddings are offset by one position. (p.3, §3.1) ^aiayn-14

> comment: The masking in the decoder is load-bearing for training. At inference the model generates one token at a time (auto-regressively), but during training all targets are available; masking is the trick that prevents information leakage from future tokens while still training in parallel. This is a train-time/inference-time asymmetry that's easy to gloss over. ^aiayn-15

> question: The decoder has three sub-layers versus two in the encoder. Does the extra cross-attention sub-layer introduce any notable computational asymmetry in practice? The paper doesn't flag this as significant but it doubles the attention computation for the decoder. ^aiayn-16

## §3.2 Attention (p.3–5)

- An attention function maps a query and a set of key-value pairs to an output; the output is a weighted sum of values, with weights computed by a compatibility function of the query and the corresponding key. (p.3–4, §3.2) ^aiayn-17
- Scaled Dot-Product Attention: compute dot products of query with all keys, divide each by √d_k, apply softmax to get weights, then weight-sum the values. Formally: Attention(Q,K,V) = softmax(QK^T / √d_k) V. (p.4, §3.2.1) ^aiayn-18
- The scaling by √d_k addresses a saturation problem: for large d_k, dot products grow large in magnitude, pushing softmax into regions with very small gradients. The scale factor is derived from the variance of the dot product: if components of q and k are independent with mean 0 and variance 1, the dot product has variance d_k. (p.4, §3.2.1) ^aiayn-19
- Additive attention (Bahdanau-style) uses a feed-forward network to compute compatibility; dot-product attention is computationally faster and more space-efficient due to optimized matrix-multiplication code, but additive attention outperforms unscaled dot-product at large d_k. (p.4, §3.2.1) ^aiayn-20

> question: The paper argues the scaling fixes the softmax-saturation issue. But scaling by √d_k is a patch derived from a variance argument, not a principled similarity function. The ablation (row B, Table 3) shows reducing d_k hurts quality, which the authors interpret as suggesting a better compatibility function may exist. Is dot-product the right inductive bias here, or just the convenient one? ^aiayn-21

> connection: Softmax over query-key dot products is structurally analogous to associative memory lookup: the query pattern activates keys by similarity, and the output is a content-addressed mixture of values. This is closer to Hopfield networks or external memory than to classical convolution or recurrence. ^aiayn-22

- Multi-Head Attention: instead of a single attention function over d_model dimensions, project Q, K, V h times with distinct learned linear projections to d_k, d_k, d_v dimensions respectively; run attention in parallel; concatenate and project. MultiHead(Q,K,V) = Concat(head_1,...,head_h)W^O, where head_i = Attention(QW_i^Q, KW_i^K, VW_i^V). (p.4–5, §3.2.2) ^aiayn-23
- In the base model: h=8 heads, d_k = d_v = d_model/h = 64. Total computation is similar to single-head attention at full dimensionality. (p.5, §3.2.2) ^aiayn-24
- Multi-head attention allows the model to jointly attend to information from different representation subspaces at different positions; a single head averages over all subspaces, inhibiting this. (p.5, §3.2.2) ^aiayn-25

> comment: Multi-head attention is essentially running several attention "views" in parallel, each potentially specializing. The ablation confirms this: single-head attention (h=1) drops 0.9 BLEU, and too many heads also hurts. The specialization claim is supported visually in the appendix — different heads capture different syntactic/semantic relations. This is a key empirical result, not just a design choice. ^aiayn-26

- The Transformer uses multi-head attention in three modes: (1) encoder-decoder attention (queries from previous decoder layer, keys/values from encoder output); (2) encoder self-attention (all from same place, previous encoder layer); (3) decoder self-attention (masked to prevent attending to future positions). (p.5, §3.2.3) ^aiayn-27

## §3.3 Position-wise Feed-Forward Networks (p.5)

- Each encoder and decoder layer includes a fully connected feed-forward network applied identically and independently to each position: FFN(x) = max(0, xW_1 + b_1)W_2 + b_2. Input/output dim is d_model=512, inner dim d_ff=2048. (p.5, §3.3) ^aiayn-28
- The same linear transformations apply across positions but use different parameters from layer to layer; described as two convolutions with kernel size 1. (p.5, §3.3) ^aiayn-29

> comment: The FFN is per-position and identical in form across positions. This is in sharp contrast to attention, which is position-interacting. So the architecture separates "communication" (attention) from "computation" (FFN) into distinct sub-layers. That separation is not named as a design principle in the paper but it is structurally real and noteworthy. ^aiayn-30

## §3.4 Embeddings and Softmax (p.5)

- Learned embeddings convert input/output tokens to d_model-dimensional vectors. The model shares the same weight matrix across the two embedding layers and the pre-softmax linear transformation; embedding weights are multiplied by √d_model. (p.5, §3.4) ^aiayn-31

## §3.5 Positional Encoding (p.6)

- Without recurrence or convolution, the model has no way to use sequence order; positional encodings are added to the input embeddings at the bottom of the encoder and decoder stacks. Same dimension d_model. (p.6, §3.5) ^aiayn-32
- Sinusoidal positional encoding: PE(pos, 2i) = sin(pos / 10000^(2i/d_model)); PE(pos, 2i+1) = cos(pos / 10000^(2i/d_model)). Wavelengths form a geometric progression from 2π to 10000·2π. (p.6, §3.5) ^aiayn-33
- The sinusoidal function was chosen because it allows the model to attend by relative position: for any fixed offset k, PE(pos+k) can be expressed as a linear function of PE(pos). (p.6, §3.5) ^aiayn-34
- Learned positional embeddings produced nearly identical results (Table 3 row E); sinusoidal chosen for possible ability to extrapolate to sequence lengths longer than those seen in training. (p.6, §3.5) ^aiayn-35

> question: The positional encoding is additive — added to the token embedding, not concatenated. This means position and content information are entangled from the start; the model must disentangle them. Is this the right design? Concatenation would keep them separate but double the dimension for positional information. The equivalence of sinusoidal and learned encodings suggests the model doesn't care much, which may mean the attention mechanism is actually robust to how position is injected. ^aiayn-36

> comment: The sinusoidal encoding is elegant in theory (the relative-position linear function property) but the result that learned encodings work just as well hints this theoretical property isn't actually being used. Or the model discovers an equivalent representation regardless. The fact that they chose sinusoidal for extrapolation is a small hedge about something they can't fully control — a note of epistemic honesty. ^aiayn-37

## §4 Why Self-Attention (p.6–7)

- Self-attention connects all positions in O(1) sequential operations; recurrent layers require O(n) sequential operations. Convolutional layers need O(n/k) or O(log_k(n)) layers to connect all positions (depending on dilation). (p.6, §4, Table 1) ^aiayn-38
- Per-layer complexity: self-attention is O(n²·d); recurrent is O(n·d²); convolutional is O(k·n·d²). For typical sentence representations where n < d, self-attention is faster than recurrence. (p.6–7, §4, Table 1) ^aiayn-39
- For very long sequences, self-attention could be restricted to a neighborhood of size r, reducing complexity to O(r·n·d) and max path length to O(n/r); the authors plan to investigate this. (p.7, §4) ^aiayn-40
- Side benefit: self-attention yields more interpretable models; attention distributions show heads attending to different tasks, with behavior related to syntactic and semantic sentence structure. (p.7, §4) ^aiayn-41

> comment: Table 1 is the paper's cleanest argument for self-attention. The tradeoff: quadratic in sequence length (n²) but constant sequential depth (O(1)). Recurrence is linear in both. For modern NLP where n is small (sentence-level) and d is large (512+), self-attention wins on parallelism while paying a manageable quadratic cost. This is a domain-specific tradeoff, not a universal win. ^aiayn-42

> connection: The O(n²·d) complexity of self-attention is the cost that later motivates sparse attention, linear attention, and state-space models. The paper is implicitly choosing a tradeoff that will define a research agenda for years: how to keep distance-invariance while reducing the quadratic cost. ^aiayn-43

## §5 Training (p.7–8)

- Training data: WMT 2014 English-German (4.5M sentence pairs, ~37K shared BPE vocabulary); WMT 2014 English-French (36M sentences, 32K word-piece vocabulary). Batches of ~25K source + 25K target tokens. (p.7, §5.1) ^aiayn-44
- Hardware: 8 NVIDIA P100 GPUs. Base model: 100K steps / 12 hours. Big model: 300K steps / 3.5 days. (p.7, §5.2) ^aiayn-45
- Learning rate schedule: increase linearly for warmup_steps=4000 steps, then decrease proportionally to the inverse square root of step number. (p.7, §5.3) ^aiayn-46
- Regularization: residual dropout (P_drop=0.1 for base model) applied to each sub-layer before residual addition; label smoothing (ε_ls=0.1) during training. Label smoothing hurts perplexity but improves accuracy and BLEU. (p.8, §5.4) ^aiayn-47

> comment: Label smoothing improving BLEU while hurting perplexity is a classic calibration tradeoff. The model learns to be less confident, which can improve generalization even as likelihood of the training distribution drops. Worth noting but this is operational detail rather than a conceptual contribution. ^aiayn-48

## §6 Results (p.8–10)

- On WMT 2014 EN-DE: Transformer (big) achieves 28.4 BLEU, surpassing all previous models including ensembles by more than 2 BLEU. On WMT 2014 EN-FR: 41.0 BLEU at less than 1/4 the training cost of the previous state of the art. (p.8, §6.1) ^aiayn-49
- Even the base Transformer model outperforms all previously published models and ensembles, at a fraction of the training cost. (p.8, §6.1) ^aiayn-50

> comment: The training cost advantage is arguably more significant than the BLEU number in terms of what the paper enables. If a model is state-of-the-art at 1/4 the training cost, it fundamentally changes what research groups can afford to explore. That's a resource democratization effect, not just a benchmark number. ^aiayn-51

- Ablation study (Table 3): (A) varying number of heads — too few (h=1) drops 0.9 BLEU; too many (h=32) also drops. Optimal at h=8. (B) reducing attention key size d_k hurts quality; authors suggest more sophisticated compatibility function may be needed. (C) bigger models are better; dropout helps. (E) learned vs. sinusoidal positional encodings produce nearly identical results. (p.9, §6.2) ^aiayn-52

> question: Row B of Table 3 is the most interesting ablation: reducing d_k hurts performance. The authors interpret this as a signal that the compatibility function (dot product) may be suboptimal. But what exactly is being measured here — is it the capacity of the attention head (fewer dimensions = less expressive key/query space) or the quality of the dot-product similarity itself? The two explanations predict different fixes. ^aiayn-53

- The Transformer generalizes to English constituency parsing (§6.3): outperforms most specific parsing models without task-specific tuning, in semi-supervised setting matches or exceeds prior state of the art. (p.9–10, §6.3) ^aiayn-54

> comment: The constituency parsing result is notable not for the number but for the principle: a model with no task-specific inductive biases (no grammar, no structure constraints) learns to parse. This suggests attention is capturing enough structural knowledge from translation training to transfer. Supports the "attention heads learn structure" claim from §4. ^aiayn-55

## §7 Conclusion + Appendix: Attention Visualizations (p.10, p.13–15)

- The Transformer is the first sequence transduction model based entirely on attention; authors plan to extend to other modalities (images, audio, video) and investigate local restricted attention for long sequences. (p.10, §7) ^aiayn-56
- Attention visualizations (Figures 3–5): individual attention heads in encoder self-attention (layer 5 of 6) show clearly differentiated behavior — one head tracks long-distance verb-phrase dependencies ("making...more difficult"), others appear specialized for anaphora resolution, others for local positional structure. (p.13–15, Appendix) ^aiayn-57

> connection: The attention head specialization visualized in the appendix isn't proven to be causal — it's consistent with the heads learning interpretable roles, but correlation with linguistic structure doesn't establish that these structures drive the computation. Still, these figures became emblematic of the interpretability narrative around transformers, which is worth flagging as an inference that got ahead of the evidence. ^aiayn-58

> agent inference: Taken together, the attention head specialization results and the constituency parsing transfer suggest that self-attention, when trained at scale, discovers a kind of implicit grammar — not designed in, but emergent. Whether this is generalizable structure or translation-specific pattern is not answered here. ^aiayn-59
