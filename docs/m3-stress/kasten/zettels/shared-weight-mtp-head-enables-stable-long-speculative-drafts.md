---
type: zettel
concepts: [recurrence, sequence-modeling, transformer]
created: 2026-06-22
kind: [synthesis, inference]
---

# Sharing parameters across multi-token prediction offsets stabilizes speculative decoding by eliminating training-inference distribution shift

Multi-Token Prediction (MTP) adds auxiliary heads to predict tokens at offsets n+1, n+2, ..., n+N simultaneously during training, improving both representation quality (by encouraging multi-step dependency capture) and inference efficiency (by enabling native speculative decoding without an external draft model). Standard MTP trains N independent heads, each specialized to one fixed offset. This design has a training-inference mismatch: during training, each head sees ground-truth hidden states; during inference, a head reused autoregressively generates from self-produced hidden states — a distribution shift that degrades acceptance rates as draft depth increases. Shared-weight MTP (as implemented in Nemotron 3 Super) replaces the N specialized heads with a single unified head trained simultaneously across all offsets. The shared head is therefore regularized across prediction horizons and exposed to hidden states at multiple stages of a generation rollout during training, not only to ground-truth states. At inference, the same head can be applied recursively to extend drafts to arbitrary depth, with more stable acceptance rates than independent offset heads. On SPEED-Bench with draft length 7, Nemotron 3 Super achieves average acceptance length 3.45, outperforming models using independent heads. The degradation in acceptance rate with draft depth remains monotone (deeper drafts are always less certain) but is substantially milder than with independent fixed-offset heads.

> agent inference: The mechanism by which shared weights reduce distribution shift — training exposes the head to predictions at multiple horizons and thus implicitly to partially self-generated hidden states — is my interpretation of why shared weights work, based on the design description and the observed robustness. The paper describes the design and the results; the mechanism is my inference.

## Links

- exemplifies [[sequence-modeling-is-context-compression-under-a-capacity-constraint]] — MTP is a form of multi-step context prediction: the model must compress information about future multiple tokens from the current hidden state; shared weights regularize this compression across different lookahead distances.
- parallels [[ssm-train-inference-duality-parallels-transformer-causal-masking]] — the MTP training-inference mismatch is structurally parallel to the train/inference asymmetry both SSMs and Transformers manage: training uses teacher-forced (ground-truth) inputs, inference generates autoregressively from self-produced states; the shared-weight fix is an approach to closing this distributional gap within the MTP architecture.

## Sources

- [[nemotron#^nem-19]]
- [[nemotron#^nem-20]]
- [[nemotron#^nem-21]]
- [[nemotron#^nem-22]]
- [[nemotron#^nem-23]]
- [[nemotron#^nem-25]]
