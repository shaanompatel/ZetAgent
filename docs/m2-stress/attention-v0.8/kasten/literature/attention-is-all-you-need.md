---
type: literature
source-file: corpus/attention-is-all-you-need.pdf
title: "Attention Is All You Need"
authors: [Vaswani, Shazeer, Parmar, Uszkoreit, Jones, Gomez, Kaiser, Polosukhin]
year: 2017
ingested: 2026-06-18
status: distilled
---

# Attention Is All You Need — literature notes

Notes grouped by document region. **Source notes** (plain bullets) restate what the document says and carry a page/section anchor + block ID. **Reader notes** (`> tag:` blockquote asides) are my own thinking; they carry a block ID and an anchor only when a specific span prompted them.

---

## Abstract (p.1)

- The dominant sequence transduction models use recurrent or convolutional networks with encoder-decoder structure; the best ones also add an attention mechanism between encoder and decoder. (p.1, Abstract) ^aiayn-01
- The authors propose the Transformer: an architecture based entirely on attention mechanisms, dispensing with recurrence and convolution. (p.1, Abstract) ^aiayn-02
- On WMT 2014 EN-DE translation, the big Transformer scores 28.4 BLEU (a machine-translation quality metric), surpassing the best prior results including ensembles by more than 2 BLEU. (p.1, Abstract) ^aiayn-03
- On WMT 2014 EN-FR, the model achieves 41.8 BLEU after 3.5 days on 8 GPUs — state of the art as a single model, at a small fraction of prior training costs. (p.1, Abstract) ^aiayn-04
- The Transformer generalizes to English constituency parsing, succeeding both with large and limited training data. (p.1, Abstract) ^aiayn-05

> comment: The title is a strong claim — attention is not merely sufficient but all that is needed. The paper's argument is structural: recurrence and convolution are *bottlenecks*, not features. Worth tracing whether the paper establishes this or merely demonstrates sufficiency. ^aiayn-06

---

## §1 Introduction (p.1–2)

- Recurrent models compute hidden states h_t as a function of h_{t-1} and the current input position t — this sequential dependency inherently precludes parallelization within a training example, a critical bottleneck at longer sequence lengths. (p.1, §1) ^aiayn-07
- Memory constraints further limit batching across sequences at long lengths. (p.1, §1) ^aiayn-08
- Recent work (factorization tricks, conditional computation) has improved efficiency of recurrent models but has not removed the fundamental constraint of sequential computation. (p.1, §1) ^aiayn-09
- Attention mechanisms have become integral to strong sequence models, allowing modeling of dependencies regardless of their distance in the input or output sequence — but in almost all prior cases, attention is used together with a recurrent network, not replacing it. (p.2, §1) ^aiayn-10
- The Transformer relies entirely on attention to draw global dependencies between input and output, replacing recurrent layers entirely. (p.2, §1) ^aiayn-11

> connection: The argument that recurrence encodes sequence order via time step (h_t depends on h_{t-1}) means removing recurrence forces the model to represent position some other way — positional encodings are not an afterthought but a structural necessity. ^aiayn-12

> question: Does removing recurrence lose anything? The paper frames it as pure gain (parallelism, path length). But recurrence has an inductive bias toward sequential locality — is that ever useful? §4 addresses this with the complexity table but doesn't revisit whether the locality prior had value. ^aiayn-13

---

## §2 Background (p.2)

- Prior parallel-computation approaches (Extended Neural GPU, ByteNet, ConvS2S) use convolutional networks to compute hidden representations in parallel for all input and output positions. In these models, the number of operations needed to relate two distant positions grows with distance — linearly for ConvS2S, logarithmically for ByteNet. (p.2, §2) ^aiayn-14
- Self-attention (also called intra-attention) relates different positions of a single sequence to compute a representation of that sequence; it has been used for reading comprehension, summarization, entailment, and sentence representation learning. (p.2, §2) ^aiayn-15
- End-to-end memory networks use a recurrent attention mechanism (not sequence-aligned recurrence) and have performed well on question answering and language modeling. (p.2, §2) ^aiayn-16
- The Transformer is, to the authors' knowledge, the first transduction model relying entirely on self-attention to compute input and output representations, without sequence-aligned RNNs or convolution. (p.2, §2) ^aiayn-17

> comment: The "to the best of our knowledge" hedge is appropriate — the novelty claim is the *combination* of: pure self-attention, no recurrence, sequence transduction (not just representation). ^aiayn-18

---

## §3.1 Encoder and Decoder Stacks (p.3)

- The encoder is a stack of N=6 identical layers, each with two sub-layers: (1) multi-head self-attention, (2) a position-wise fully connected feed-forward network. Each sub-layer has a residual connection followed by layer normalization: output = LayerNorm(x + Sublayer(x)). (p.3, §3.1) ^aiayn-19
- All sub-layers and embedding layers produce outputs of dimension d_model = 512, enabling the residual connections. (p.3, §3.1) ^aiayn-20
- The decoder has the same N=6 structure but adds a third sub-layer that performs multi-head attention over the encoder output (cross-attention). The decoder's self-attention sub-layer is modified with masking to prevent attending to subsequent positions, ensuring predictions for position i depend only on positions less than i. (p.3, §3.1) ^aiayn-21
- The output embeddings are offset by one position (shifted right) to enforce the auto-regressive property at inference time. (p.3, §3.1) ^aiayn-22

> comment: The decoder's masking is a design choice with a train/inference asymmetry baked in: at training time teacher forcing lets all positions be computed in parallel (masking enforces causality); at inference, generation is still sequential left-to-right. The paper is less explicit about this asymmetry than it deserves. ^aiayn-23

> question: Why LayerNorm rather than BatchNorm here? The paper doesn't say — it cites [1] for LayerNorm but doesn't argue the choice. BatchNorm has sequence-length dependence issues; LayerNorm doesn't. This probably matters a lot in practice. ^aiayn-24

---

## §3.2 Attention (p.4–5)

- An attention function maps a query and a set of key-value pairs to an output; the output is a weighted sum of values, where each value's weight is computed by a compatibility function of the query with the corresponding key. (p.4, §3.2) ^aiayn-25
- Scaled dot-product attention: Attention(Q,K,V) = softmax(QK^T / √d_k) · V. Queries and keys have dimension d_k, values have dimension d_v. The scaling by 1/√d_k counteracts the tendency of dot products to grow large in magnitude at large d_k, which pushes softmax into regions of very small gradient. (p.4, §3.2.1) ^aiayn-26
- Dot-product attention is faster and more space-efficient than additive attention (which uses a feed-forward network to compute compatibility) because it exploits highly optimized matrix multiplication. For small d_k both perform similarly; additive attention outperforms unscaled dot-product at larger d_k. (p.4, §3.2.1) ^aiayn-27
- The footnote gives the variance argument: if q and k have independent components with mean 0 and variance 1, their dot product has variance d_k, so dividing by √d_k restores unit variance. (p.4, §3.2.1 footnote) ^aiayn-28

> question: The variance argument fixes the *scale* of the dot product but doesn't address whether dot-product is the *right* compatibility measure at all. It's a practical patch on a particular choice of similarity function. The ablation in Table 3 row (B) shows reducing d_k hurts, and the authors say a "more sophisticated compatibility function may be beneficial" — so the authors themselves flag this as provisional. ^aiayn-29

> connection: Attention as query-key-value lookup is structurally identical to content-addressable memory / associative retrieval: the query is a probe, keys index stored patterns, values are retrieved data. The softmax makes it a soft (differentiable) lookup rather than hard. This is a reframing worth a zettel — it places attention in the family of memory-access mechanisms. ^aiayn-30

- Multi-head attention linearly projects Q, K, V h times to d_k, d_k, d_v dimensions (different projections per head), applies attention in parallel on each projection, concatenates the h outputs, and applies a final linear projection. (p.4–5, §3.2.2) ^aiayn-31
- The motivation: a single attention head averaging over positions is inhibited from attending to information from different representation subspaces simultaneously; multiple heads in parallel can attend to different aspects. (p.5, §3.2.2) ^aiayn-32
- With h=8 heads and d_model=512, each head uses d_k=d_v=64, keeping the total computation roughly equal to single-head attention at full dimensionality. (p.5, §3.2.2) ^aiayn-33

> comment: The multi-head design is elegant: you get diversity of attention subspaces at no net computational cost by reducing per-head dimension. But this also means each head has limited capacity — the head count and d_k are in tension. The ablation (Table 3 row A) shows both too few (1 head, −0.9 BLEU) and too many (32 heads, −0.4 BLEU) hurt, suggesting the trade-off is real. ^aiayn-34

- The Transformer uses attention in three distinct ways: (1) encoder self-attention — each position attends to all positions in the previous encoder layer; (2) decoder self-attention — each position in the decoder attends to all positions up to and including that position (causal masking); (3) encoder-decoder cross-attention — decoder queries attend over all encoder positions. (p.5, §3.2.3) ^aiayn-35

---

## §3.3 Position-wise Feed-Forward Networks (p.5)

- Each encoder and decoder layer includes a position-wise FFN applied identically and independently to each position: FFN(x) = max(0, xW_1 + b_1)W_2 + b_2. The inner layer has dimension d_ff=2048; input/output dimension is d_model=512. (p.5, §3.3) ^aiayn-36
- The same linear transformations are used across positions within a layer; different layers use different parameters. This is equivalent to two 1×1 convolutions. (p.5, §3.3) ^aiayn-37

> comment: The FFN is the part of the Transformer that operates *locally* — one position at a time. The attention sub-layer handles position *interactions*; the FFN handles per-position transformation. This division of labor between mixing (attention) and processing (FFN) is architecturally clean and probably explains a lot of the model's behavior. ^aiayn-38

---

## §3.4 Embeddings and Softmax (p.5)

- The same learned weight matrix is shared between the two input embedding layers (encoder input, decoder input) and the pre-softmax linear transformation, following Press & Wolf [30]. In the embedding layers, these weights are multiplied by √d_model. (p.5, §3.4) ^aiayn-39

> question: Why multiply embeddings by √d_model? The paper doesn't explain. This rescaling likely counteracts the 1/√d_k division in attention — keeping the positional encoding and embedding magnitudes compatible — but this is inference, not stated. ^aiayn-40

---

## §3.5 Positional Encoding (p.6)

- Since the model has no recurrence or convolution, it must explicitly inject position information. Positional encodings with the same dimension d_model as the embeddings are added to the input embeddings at the bottom of encoder and decoder stacks. (p.6, §3.5) ^aiayn-41
- The authors use sinusoidal positional encodings: PE(pos, 2i) = sin(pos / 10000^(2i/d_model)), PE(pos, 2i+1) = cos(pos / 10000^(2i/d_model)). Wavelengths form a geometric progression from 2π to 10000·2π. (p.6, §3.5) ^aiayn-42
- The sinusoidal choice is motivated by the hypothesis that the model can attend by relative position, since PE(pos+k) can be represented as a linear function of PE(pos) for any fixed offset k. (p.6, §3.5) ^aiayn-43
- The sinusoidal version was also chosen over learned positional embeddings because it may allow extrapolation to sequence lengths longer than those seen during training. (p.6, §3.5) ^aiayn-44
- Table 3 row (E) confirms the two approaches produce nearly identical results. (p.9, §6.2) ^aiayn-45

> question: The extrapolation argument for sinusoidal encodings is a hypothesis, not an empirical result in this paper. The ablation only compares on the *same* length distribution. Whether sinusoidal actually extrapolates better to longer sequences is untested here. ^aiayn-46

> connection: Removing recurrence converts sequence order from an inherent feature of the computational graph (h_t depends on h_{t-1}) into an *explicit learned representation choice*. This is a deep architectural shift — order is now a plug-in module, not a structural given. Sinusoidal and learned encodings are two choices in a design space that didn't exist for RNNs. ^aiayn-47

---

## §4 Why Self-Attention (p.6–7)

- Table 1 compares self-attention, recurrent, and convolutional layers on: per-layer complexity, sequential operations (minimum), and maximum path length between positions. (p.6, §4) ^aiayn-48
  - Self-attention: O(n²·d) complexity, O(1) sequential ops, O(1) max path length.
  - Recurrent: O(n·d²) complexity, O(n) sequential ops, O(n) max path length.
  - Convolutional (kernel k): O(k·n·d²) complexity, O(1) sequential ops, O(log_k(n)) path length.
- Self-attention connects all positions in a constant number of sequential operations (O(1)), making long-range dependencies maximally easy to learn — no path length to traverse. (p.6–7, §4) ^aiayn-49
- Recurrent layers require O(n) sequential operations, creating gradient paths proportional to sequence length — this is the fundamental difficulty of learning long-range dependencies in RNNs. (p.7, §4) ^aiayn-50
- Self-attention is faster than recurrent layers per layer when sequence length n is smaller than representation dimensionality d — the case for typical word-piece or byte-pair token representations. (p.7, §4) ^aiayn-51
- For very long sequences, restricted self-attention (attending only to a neighborhood of size r) reduces per-layer complexity to O(r·n·d) and increases max path length to O(n/r) — a proposed future extension. (p.7, §4) ^aiayn-52
- A convolutional layer with kernel k < n does not connect all positions; a stack of O(n/k) layers is needed (dilated: O(log_k(n)) layers). Separable convolutions reduce complexity but even then are comparable to self-attention plus FFN combined. (p.7, §4) ^aiayn-53
- A side benefit noted: self-attention could yield more interpretable models. Attention head visualizations (appendix) show individual heads apparently specializing on distinct linguistic phenomena. (p.7, §4) ^aiayn-54

> comment: The complexity table is illuminating but the comparison is somewhat asymmetric: self-attention's quadratic cost in n is the *worst* case metric, but the paper quickly notes it's fine when n < d (which is usually true). The table makes RNNs look strictly worse, but the quadratic memory footprint of attention becomes a real problem at long context — the paper foreshadows this with the restricted-attention idea. ^aiayn-55

> inference: The authors' three desiderata (complexity, parallelism, path length) are framed as independent, but they trade off against each other when you try to extend to very long sequences. Restricted attention improves complexity at the cost of longer paths — exactly the RNN trade-off, just at a different operating point. This suggests attention and recurrence are points on a locality/global-reach continuum, not categorically different kinds of model. ^aiayn-56

---

## §5 Training (p.7–8)

- Trained on WMT 2014 EN-DE (4.5M sentence pairs, byte-pair encoding, ~37K shared vocabulary) and WMT 2014 EN-FR (36M sentence pairs, 32K word-piece vocabulary). Batches of ~25K source and ~25K target tokens. (p.7, §5.1) ^aiayn-57
- Hardware: 8 NVIDIA P100 GPUs. Base model: ~0.4s/step, 100K steps (12 hours). Big model: ~1.0s/step, 300K steps (3.5 days). (p.8, §5.2) ^aiayn-58
- Optimizer: Adam (β_1=0.9, β_2=0.98, ε=10^{-9}) with a warmup-then-decay learning rate schedule: lrate = d_model^{-0.5} · min(step^{-0.5}, step · warmup_steps^{-1.5}), warmup_steps=4000. (p.8, §5.3) ^aiayn-59
- Regularization: residual dropout (P_drop=0.1 for base model) on each sub-layer output before residual add; also dropout on embedding + positional encoding sums. Label smoothing ε_ls=0.1 — hurts perplexity but improves BLEU. (p.8, §5.4) ^aiayn-60

> comment: Training recipe is operational detail. The interesting signal is label smoothing: it explicitly trades perplexity (log-likelihood) for accuracy/BLEU. This is a known result but worth noting — the model learns to be less confident, which apparently helps with the diversity required for good translation. ^aiayn-61

---

## §6.1 Machine Translation Results (p.8)

- On EN-DE: Transformer big achieves 28.4 BLEU, outperforming the best previously reported models (including ensembles) by more than 2.0 BLEU. Even the base Transformer (27.3 BLEU) surpasses all prior single-model and ensemble results. (p.8, §6.1) ^aiayn-62
- On EN-FR: big Transformer achieves 41.8 BLEU — state of the art as a single model, at less than 1/4 the training cost of the previous best single-model. (p.8, §6.1) ^aiayn-63
- Training cost (FLOPs): base model at 3.3×10^18 FLOPs is substantially cheaper than ConvS2S (9.6×10^18), GNMT+RL (1.8×10^20), or any ensemble. (p.8–9, Table 2) ^aiayn-64

> comment: The efficiency claim deserves scrutiny — the FLOP advantage is compared to models trained much longer. The big Transformer at 2.3×10^19 FLOPs is cheaper than GNMT ensembles but not dramatically cheaper than some single models. The base model comparison is the strongest efficiency story. ^aiayn-65

---

## §6.2 Model Variations / Ablations (p.9)

- Varying number of attention heads (Table 3 row A): single-head (h=1) hurts by ~0.9 BLEU vs base (h=8); too many heads (h=32) hurts by ~0.4 BLEU while reducing d_k to 16. Optimal is h=8 at d_k=64. (p.9, §6.2) ^aiayn-66
- Reducing d_k (row B) hurts model quality, suggesting determining compatibility is not easy and a more sophisticated compatibility function than dot product may be beneficial. (p.9, §6.2) ^aiayn-67
- Bigger models are better; dropout is important for avoiding overfitting; label smoothing helps (rows C, D). (p.9, §6.2) ^aiayn-68
- Replacing sinusoidal positional encoding with learned positional embeddings produces nearly identical results (row E, 4.92 vs 4.92 PPL, 25.7 vs 25.8 BLEU). (p.9, §6.2) ^aiayn-69

> comment: Row B (reducing d_k hurts) is the empirical hook for the claim that dot-product similarity is limited as a compatibility function. The authors call it out in the text. This is notable: the paper introduces scaled dot-product attention while simultaneously providing evidence that the dot-product similarity primitive may not be the right choice. A tension in the architecture is flagged but not resolved. ^aiayn-70

---

## §6.3 English Constituency Parsing (p.9–10)

- A 4-layer Transformer with d_model=1024 trained on WSJ Penn Treebank (~40K sentences) achieves 91.3 F1 (WSJ-only) and 92.7 F1 (semi-supervised with 17M high-confidence Berkeley Parser sentences) — competitive with or better than most prior specialized parsers. (p.9–10, §6.3) ^aiayn-71
- This is achieved without task-specific tuning; the model used small number of experiments to set dropout, learning rate, and beam size only. (p.10, §6.3) ^aiayn-72

> comment: The generalization result is meaningful because parsing has structural constraints (output length >> input length, tree structure) quite different from MT. That the Transformer handles it well with minimal tuning suggests the attention mechanism is genuinely general-purpose, not MT-specific. ^aiayn-73

---

## §7 Conclusion (p.10)

- The Transformer is the first sequence transduction model based entirely on attention, replacing recurrent layers with multi-headed self-attention. (p.10, §7) ^aiayn-74
- The authors express intent to extend the Transformer to problems beyond text — images, audio, video — and to investigate local, restricted attention mechanisms for handling large inputs/outputs. Making generation less sequential is stated as a research goal. (p.10, §7) ^aiayn-75

> prediction: The "less sequential generation" goal anticipates parallel decoding techniques (e.g. non-autoregressive models). This was indeed a major subsequent research direction. ^aiayn-76

> connection: The stated intent to apply Transformer to images/audio/video presages Vision Transformer (ViT), Whisper, and multimodal models. The generalization claim from §6.3 parsing is the first evidence — the architecture abstracts over domain. ^aiayn-77

---

## Appendix: Attention Visualizations (p.13–15)

- Figure 3 (p.13): In encoder self-attention layer 5 of 6, many heads track long-distance dependencies of the verb "making" to complete the phrase "making...more difficult." (p.13, Appendix) ^aiayn-78
- Figure 4 (p.14): Two attention heads in encoder layer 5 appear to perform anaphora resolution — for the word "its," heads 5 and 6 attend sharply to "Law" and "application" respectively. The attention is very sharp (near-categorical) for this word. (p.14, Appendix) ^aiayn-79
- Figure 5 (p.15): Two heads from encoder self-attention layer 5 show qualitatively different attention patterns — one appears more syntactically structured, one more diffuse. The authors conclude heads clearly learn to perform different tasks. (p.15, Appendix) ^aiayn-80

> comment: The visualization evidence is suggestive but anecdotal — three examples from one trained model. The claim that "individual attention heads clearly learn to perform different tasks" (p.7) is somewhat stronger than what the figures actually demonstrate. The figures show *that* heads differ and *examples* of what they attend to; they do not show systematic specialization across many examples. This distinction matters: emergent specialization observed in a handful of examples may not generalize. ^aiayn-81

> connection: Head specialization (if real and systematic) connects to the multi-head motivation in §3.2.2: attending to different representation subspaces. The visualizations are meant to provide face validity for that design choice, but the anecdote status weakens the argument. A proper study would need to probe heads across a large test set. ^aiayn-82
