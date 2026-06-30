---
type: literature
source-file: corpus/attention-is-all-you-need.pdf
title: "Attention Is All You Need"
authors: [Vaswani, Shazeer, Parmar, Uszkoreit, Jones, Gomez, Kaiser, Polosukhin]
year: 2017
ingested: 2026-06-30
status: distilled
---

# Attention Is All You Need — literature notes

Notes follow the document, grouped by region. **Source notes** (plain bullets) restate what the
document says and carry a page/section anchor + block ID. **Reader notes** (`> <tag>:` blockquote
asides) are the agent's own thinking and carry a block ID; an anchor only when a span prompted them.

## Abstract, §1 Introduction (p.1–2)

- The Transformer is a new architecture based solely on attention, dispensing with recurrence and convolution entirely. (p.1, Abstract) ^aiayn-01
- The Transformer achieves 28.4 BLEU on WMT 2014 English-to-German (a >2 BLEU improvement over prior best, including ensembles) and a state-of-the-art single-model 41.8 BLEU on WMT 2014 English-to-French, after 3.5 days of training on eight GPUs. (p.1, Abstract) ^aiayn-02
- Recurrent models factor computation along input/output symbol positions, generating a sequence of hidden states h_t as a function of h_{t-1} and the input at position t — this sequential dependency is inherent and precludes within-example parallelization. (p.1, §1) ^aiayn-03
  > comment: This is the core bottleneck the whole paper exists to remove — worth a zettel on its own, since everything else (parallelism, training speed, path length) traces back to this one structural fact. ^aiayn-04
- The sequential-computation constraint becomes critical at longer sequence lengths because memory constraints limit batching across examples. (p.1, §1) ^aiayn-05
- Attention mechanisms allow modeling dependencies "without regard to their distance" in input or output sequences, and prior to this paper were used in conjunction with a recurrent network, not as a replacement for one. (p.1, §1) ^aiayn-06
  > connection: This framing — distance-independence — is the seed of the path-length argument later (Table 1, §4). The abstract's "dispensing with recurrence" claim and this distance-independence property are two sides of the same move. ^aiayn-07

## §2 Background (p.2)

- Prior work (Extended Neural GPU, ByteNet, ConvS2S) reduces sequential computation using convolutions as the basic building block, computing hidden representations for all input/output positions in parallel — but the number of operations needed to relate two arbitrary positions grows with distance between them: linearly for ConvS2S, logarithmically for ByteNet. (p.2, §2) ^aiayn-08
- The Transformer reduces the number of operations to relate any two positions to a constant, at the cost of reduced effective resolution from averaging attention-weighted positions — an effect counteracted with Multi-Head Attention. (p.2, §2) ^aiayn-09
  > question: "Reduced effective resolution" from averaging is asserted but not directly measured here — is multi-head attention's fix empirically validated elsewhere in the paper, or just architecturally motivated? (resolved below: ablation table 3 row (A) shows single-head attention is 0.9 BLEU worse, so yes, validated.) ^aiayn-10
- Self-attention (intra-attention) relates different positions of a single sequence to compute a representation of that sequence, and has been used successfully in reading comprehension, summarization, textual entailment, and learning sentence representations. (p.2, §2) ^aiayn-11
- The Transformer is described as the first transduction model relying entirely on self-attention to compute representations of its input and output, without using sequence-aligned RNNs or convolution. (p.2, §2) ^aiayn-12

## §3 Model Architecture, §3.1 Encoder/Decoder Stacks (p.2–3)

- The Transformer follows an encoder-decoder structure: the encoder maps an input symbol sequence to a sequence of continuous representations; given that, the decoder generates an output sequence one element at a time, auto-regressively (consuming previously generated symbols as additional input). (p.2, §3) ^aiayn-13
- The encoder is a stack of N=6 identical layers, each with two sub-layers: multi-head self-attention, then a position-wise fully connected feed-forward network; each sub-layer has a residual connection followed by layer normalization, i.e. LayerNorm(x + Sublayer(x)); all sub-layers and embedding layers produce outputs of dimension d_model=512. (p.3, §3.1) ^aiayn-14
- The decoder is also a stack of N=6 identical layers, with a third sub-layer inserted that performs multi-head attention over the encoder stack's output; the decoder's self-attention sub-layer is modified (masked) to prevent positions from attending to subsequent positions, which combined with the output embeddings being offset by one position ensures predictions for position i depend only on known outputs at positions < i. (p.3, §3.1) ^aiayn-15
  > comment: The masking + offset-by-one combination is the mechanism that gives the decoder its train/inference parity (teacher forcing at train time looks structurally like autoregressive generation at inference time). Central machinery — worth a zettel even though it's not flashy. ^aiayn-16

## §3.2 Attention (p.3–5)

- An attention function maps a query and a set of key-value pairs to an output; the output is a weighted sum of the values, where each value's weight is computed by a compatibility function of the query with the corresponding key. (p.3, §3.2) ^aiayn-17
- Scaled dot-product attention computes Attention(Q,K,V) = softmax(QK^T / sqrt(d_k)) V — dot products of queries and keys, scaled by 1/sqrt(d_k), then softmaxed to weight the values. (p.4, §3.2.1) ^aiayn-18
- Dot-product attention is identical to additive attention except for the 1/sqrt(d_k) scaling factor; dot-product attention is much faster and more space-efficient in practice because it can use highly optimized matrix multiplication, while the two are similar in theoretical complexity. (p.4, §3.2.1) ^aiayn-19
- For small d_k the two mechanisms (additive, dot-product) perform similarly; the authors suspect that for large d_k, dot products grow large in magnitude, pushing softmax into regions with extremely small gradients — illustrated by the variance argument: if q, k components are independent random variables with mean 0 variance 1, their dot product has mean 0 and variance d_k. Scaling by 1/sqrt(d_k) counteracts this. (p.4, §3.2.1, footnote 4) ^aiayn-20
  > question: Why sqrt(d_k) specifically rather than a learned temperature parameter? The variance argument justifies *a* fix for the scale, but doesn't establish that a fixed analytical scale is better than letting the model learn the right temperature. ^aiayn-21
- Multi-head attention linearly projects queries, keys, and values h times with different learned projections to d_k, d_k, d_v dimensions, performs attention in parallel on each projected version, concatenates the results, and projects once more: MultiHead(Q,K,V) = Concat(head_1,...,head_h) W^O, where head_i = Attention(QW_i^Q, KW_i^K, VW_i^V). (p.5, §3.2.2) ^aiayn-22
- Multi-head attention lets the model jointly attend to information from different representation subspaces at different positions; a single attention head's averaging inhibits this. (p.5, §3.2.2) ^aiayn-23
- The paper uses h=8 parallel attention heads with d_k = d_v = d_model/h = 64; because each head's dimension is reduced, the total computational cost is similar to single-head attention at full dimensionality. (p.5, §3.2.2) ^aiayn-24
- The Transformer uses multi-head attention in three places: (1) encoder-decoder attention, where queries come from the previous decoder layer and keys/values come from the encoder output, letting every decoder position attend over all input positions; (2) encoder self-attention, where queries/keys/values all come from the previous encoder layer's output; (3) decoder self-attention, masked to prevent leftward information flow (illegal connections set to -inf before softmax) so each position can only attend up to and including itself, preserving the auto-regressive property. (p.5, §3.2.3) ^aiayn-25

## §3.3–3.5 FFN, Embeddings, Positional Encoding (p.5–6)

- Each encoder/decoder layer also contains a position-wise feed-forward network applied identically to each position separately: FFN(x) = max(0, xW_1+b_1)W_2+b_2 — two linear transformations with a ReLU in between; equivalently described as two convolutions with kernel size 1; parameters differ from layer to layer; d_model=512, inner-layer dimensionality d_ff=2048. (p.5, §3.3) ^aiayn-26
- The model shares the same learned weight matrix between the two embedding layers and the pre-softmax linear transformation, and multiplies embedding weights by sqrt(d_model). (p.5, §3.4) ^aiayn-27
- Since the model has no recurrence or convolution, positional encodings are added to the input embeddings (same dimension as embeddings, so they can be summed) to inject information about token order. (p.6, §3.5) ^aiayn-28
- The chosen positional encoding uses sine and cosine functions of different frequencies: PE(pos,2i) = sin(pos/10000^(2i/d_model)), PE(pos,2i+1) = cos(pos/10000^(2i/d_model)); each encoding dimension corresponds to a sinusoid with wavelengths forming a geometric progression from 2π to 10000·2π. (p.6, §3.5) ^aiayn-29
- The authors hypothesized the sinusoidal form would let the model easily learn to attend by relative positions, since PE_{pos+k} can be expressed as a linear function of PE_pos for any fixed offset k. (p.6, §3.5) ^aiayn-30
- They also tried learned positional embeddings and found nearly identical results to the sinusoidal version (Table 3 row (E)), but chose sinusoidal because it may let the model extrapolate to sequence lengths longer than those seen during training. (p.6, §3.5) ^aiayn-31
  > question: Did the paper actually test extrapolation to longer sequences, or is this purely a hypothesized benefit never empirically checked? Worth verifying forward — if untested, "may allow" is doing a lot of work. ^aiayn-32

## §4 Why Self-Attention (p.6–7) — Table 1

- Table 1 compares self-attention, recurrent, convolutional, and restricted self-attention layers on three axes: complexity per layer, minimum sequential operations, and maximum path length between any two positions. Self-attention: O(n²·d) complexity, O(1) sequential ops, O(1) max path length. Recurrent: O(n·d²) complexity, O(n) sequential ops, O(n) max path length. Convolutional: O(k·n·d²) complexity, O(1) sequential ops, O(log_k(n)) max path length. Restricted self-attention: O(r·n·d) complexity, O(1) sequential ops, O(n/r) max path length. (p.6, Table 1) ^aiayn-33
  > comment: This table is the quantitative backbone of the whole "why self-attention" argument — the O(1) path length is the headline number, but notice self-attention's per-layer complexity is O(n²) which recurrent's O(n) is not — there's a real cost being paid (quadratic in sequence length) for that O(1) path length. The paper itself flags this as the motivation for restricted self-attention. ^aiayn-34
- Self-attention layers connect all positions with a constant number of sequentially executed operations, whereas a recurrent layer requires O(n) sequential operations; self-attention layers are faster than recurrent layers per-layer whenever sequence length n is smaller than representation dimension d, which is most often the case for sentence representations used by state-of-the-art machine translation models (e.g. with word-piece or byte-pair tokenization). (p.6–7, §4) ^aiayn-35
  > comment: "Faster than recurrent whenever n < d" is a real scope condition, not a universal claim — important to preserve when distilling: the speed advantage is conditional on typical NLP sequence lengths being shorter than the model's hidden dimension. ^aiayn-36
- To handle very long sequences, self-attention could be restricted to a neighborhood of size r around the output position, increasing maximum path length to O(n/r); the paper notes this as future work, not something they evaluate. (p.7, §4) ^aiayn-37
- A single convolutional layer with kernel width k < n does not connect all pairs of positions; doing so requires a stack of O(n/k) layers (contiguous kernels) or O(log_k(n)) layers (dilated convolutions), increasing the length of the longest paths between positions; convolutional layers are generally k times more expensive than recurrent layers, though separable convolutions reduce this to a complexity equal to the combination of a self-attention layer and a point-wise feed-forward layer — the approach this paper takes. (p.7, §4) ^aiayn-38
  > connection: The authors note their FFN sub-layer is structurally what a separable convolution would cost — so the Transformer block (self-attention + FFN) is, in a complexity sense, comparable to a separable-convolution stack while achieving O(1) path length instead of O(log_k(n)). That's a strong implicit argument for the architecture they didn't fully spell out as a single claim. ^aiayn-39
- As a side benefit, self-attention could yield more interpretable models — the authors inspect attention distributions and report that individual heads appear to learn distinct tasks, with many exhibiting behavior related to syntactic and semantic sentence structure. (p.7, §4) ^aiayn-40

## §5 Training (p.7)

- Trained on WMT 2014 English-German (~4.5M sentence pairs, byte-pair encoded, ~37000-token shared vocabulary) and the larger WMT 2014 English-French (36M sentences, 32000-token word-piece vocabulary); sentence pairs batched by approximate sequence length, each batch ~25000 source + ~25000 target tokens. (p.7, §5.1) ^aiayn-41
- Base models trained on 8 NVIDIA P100 GPUs, ~0.4s/step, 100,000 steps (12 hours total); big models trained 300,000 steps (3.5 days), ~1.0s/step. (p.7, §5.2) ^aiayn-42
- Used Adam optimizer (β1=0.9, β2=0.98, ε=1e-9) with a learning-rate schedule that increases linearly for the first warmup_steps (=4000) then decreases proportionally to the inverse square root of the step number. (p.7, §5.3) ^aiayn-43

## §5.4 Regularization, §6 Results (p.8–9) — Tables 2 and 3

- Three regularization techniques are used during training: residual dropout (applied to each sub-layer's output before it is added back and normalized, and to the embedding+positional-encoding sums; base model rate P_drop=0.1) and label smoothing (ε_ls=0.1), which hurts perplexity (the model learns to be more unsure) but improves accuracy and BLEU. (p.8, §5.4) ^aiayn-44
  > comment: Label smoothing trading perplexity for BLEU is a small but genuine tension worth noting — a metric the model is *not* directly optimized to look good on (perplexity) gets worse while the metric that matters (BLEU) improves. A calibration/accuracy tradeoff. ^aiayn-45
- Table 2: the Transformer (big) achieves 28.4 BLEU on EN-DE and 41.8 BLEU on EN-FR, beating all previously reported single models and ensembles, at a fraction of the training cost (FLOPs) of competing models — e.g. 2.3·10^19 FLOPs for the big model vs 1.2·10^21 for the ConvS2S ensemble on EN-FR (roughly two orders of magnitude less compute). Even the smaller base model (3.3·10^18 FLOPs) surpasses all previously published models and ensembles on EN-DE. (p.8, Table 2, §6.1) ^aiayn-46
- For inference, the base models used a single model from averaging the last 5 checkpoints (10-min intervals); big models averaged the last 20 checkpoints; beam search with beam size 4 and length penalty α=0.6; max output length = input length + 50, with early termination. (p.8, §6.1) ^aiayn-47
- Table 3 ablations on the base model (English-to-German dev set, newstest2013): row (A) varies number of heads / d_k / d_v holding total computation constant — single-head attention is 0.9 BLEU worse than the best setting, but quality also drops off with too many heads (32 heads: 25.4 BLEU vs 8 heads baseline 25.8). (p.9, Table 3, §6.2) ^aiayn-48
- Row (B): reducing attention key size d_k hurts model quality (e.g. d_k=16 → 25.1 BLEU vs base 25.8); the authors suggest this shows determining compatibility is not easy and a more sophisticated compatibility function than dot product might help. (p.9, §6.2) ^aiayn-49
  > connection: This directly answers the earlier reader question (^aiayn-21/^aiayn-10) about whether dot-product is the right primitive — the authors themselves flag it as possibly insufficient, based on this ablation. That's the authors' own hedge, not just my inference. ^aiayn-50
- Rows (C)/(D): bigger models perform better, and dropout is very helpful in avoiding over-fitting. Row (E): replacing sinusoidal positional encoding with learned positional embeddings gives nearly identical results to the base model (25.7 vs 25.8 BLEU). (p.9, §6.2) ^aiayn-51

## §6.3 English Constituency Parsing (p.9–10) — Table 4

- To test generalization beyond translation, the authors applied the Transformer to English constituency parsing — a task with strong structural output constraints and output significantly longer than input, where RNN sequence-to-sequence models have historically not reached state-of-the-art in small-data regimes. (p.9, §6.3) ^aiayn-52
- They trained a 4-layer transformer (d_model=1024) on the WSJ portion of the Penn Treebank (~40K training sentences) in a WSJ-only setting, and separately in a semi-supervised setting using ~17M sentences from larger high-confidence corpora; only a small number of experiments were run to select hyperparameters, with most settings carried over unchanged from the EN-DE base translation model. (p.9, §6.3) ^aiayn-53
- Despite minimal task-specific tuning, the Transformer scored 91.3 F1 (WSJ-only) and 92.7 F1 (semi-supervised) on WSJ section 23 — outperforming nearly all previously reported models except the Recurrent Neural Network Grammar, and in the WSJ-only setting outperforming the BerkeleyParser (an RNN sequence-to-sequence baseline) even though the Transformer trained on only the 40K-sentence WSJ set. (p.10, Table 4, §6.3) ^aiayn-54
  > comment: This is the generalization evidence — the architecture wasn't tuned for parsing at all, just dropped onto a structurally different task (large structured discrete output vs. translation) and still competitive. Worth a zettel: it argues the Transformer's advantage isn't translation-specific. ^aiayn-55

## §7 Conclusion (p.10)

- The paper concludes by stating the Transformer is the first sequence transduction model based entirely on attention, replacing the recurrent layers most commonly used in encoder-decoder architectures with multi-headed self-attention, and that it trains significantly faster than recurrent- or convolutional-layer architectures while achieving new state-of-the-art BLEU on both EN-DE and EN-FR translation tasks. (p.10, §7) ^aiayn-56
- The authors state future plans to extend the Transformer to non-text input/output modalities (images, audio, video), investigate local/restricted attention for large inputs/outputs, and pursue making generation "less sequential" as a research goal. (p.10, §7) ^aiayn-57
  > question: "Making generation less sequential" is a striking line given the decoder is still autoregressive (one token at a time, §3.1) — the parallelism win they achieved is in *training* (teacher forcing), not in autoregressive inference. Is the conclusion implicitly admitting inference-time sequentiality is the next bottleneck? ^aiayn-58
  > agent inference: Read alongside the masked-decoder mechanism (^aiayn-15/^aiayn-16), this suggests a real asymmetry the paper doesn't dwell on: the Transformer removes recurrence's sequential constraint at *training* time (all positions computed in parallel against ground truth) but not at *inference* time (decoding is still one position at a time, autoregressively). The "less sequential" conclusion line seems to gesture at exactly this gap. ^aiayn-59

## Appendix — Attention Visualizations (p.13–15)

- Figure 3 shows an example (encoder self-attention, layer 5 of 6) where multiple attention heads attend to a long-distance dependency of the verb "making," completing the phrase "making ... more difficult" — illustrating attention following long-distance dependencies directly, in one hop. (p.13, Appendix, Fig. 3) ^aiayn-60
- Figure 4 shows two attention heads (same layer) whose behavior appears to track anaphora resolution — e.g., attending sharply from "its" back to the noun it refers to. (p.14, Appendix, Fig. 4) ^aiayn-61
- Figure 5 shows two different attention heads exhibiting distinct, apparently structure-sensitive behavior on the same sentence, supporting the claim (§4) that individual heads learn to perform different tasks. (p.15, Appendix, Fig. 5) ^aiayn-62
  > comment: These three figures are the concrete evidence behind the §4 interpretability claim (^aiayn-40) — worth keeping in mind together as the source for any zettel about emergent head specialization, since the claim in §4 is fairly bare without pointing at what these figures actually show (anaphora, long-distance syntactic dependency, distinct per-head behavior). ^aiayn-63

## Recall sweep

  > connection: Table 1's theoretical complexity argument (^aiayn-33/^aiayn-34, O(1) path length, O(n) sequential ops for self-attention vs recurrent) and Table 2's empirical training-cost numbers (^aiayn-46, ~2 orders of magnitude fewer FLOPs than competing ensembles) are two independent lines of evidence for the same underlying claim — removing recurrence's sequential dependency converts into a real, measured training-efficiency win, not just an asymptotic one. The paper never states this cross-table connection explicitly; it's implied by reading both tables together. ^aiayn-64
  > connection: §1's framing that attention was previously used only "in conjunction with" a recurrent network (^aiayn-06), combined with the encoder-decoder attention sub-layer's description in §3.2.3 (^aiayn-25) — which preserves an attention-over-encoder-output mechanism structurally similar to prior seq2seq-with-attention work — shows the Transformer's real novelty isn't inventing attention, it's deleting recurrence and showing attention alone suffices (the self-attention sub-layers replace what recurrence used to do; encoder-decoder attention is the one part of the architecture that *was* already standard). ^aiayn-65
  > comment: Re-reading §3.1's masking description (^aiayn-15) against the conclusion's "less sequential" goal (^aiayn-57/^aiayn-59) in hindsight: nowhere does the body of the paper explicitly state that inference remains autoregressive/sequential while training is parallel — a reader has to infer this by combining the masking mechanism with the conclusion's forward-looking statement. This is exactly the kind of claim implied across sections but never stated as a single sentence anywhere. ^aiayn-66
