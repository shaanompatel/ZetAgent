---
type: concepts
---

# Concept vocabulary

One entry per concept, alphabetical:

- **attention** — a mechanism that weights values by query-key compatibility, computing output as a weighted sum of values.
- **autoregressive** — a generation process where each position depends only on previous outputs, requiring left-to-right decoding.
- **encoder-decoder** — an architecture pattern where an encoder processes input to a representation and a decoder generates output from that representation.
- **feed-forward** — a fully-connected network sub-layer applying the same non-linear transformation to each position independently.
- **layer-normalization** — a normalization technique that normalizes activations across the feature dimension per example, enabling more stable training of deep networks.
- **long-range-dependencies** — relationships between distant positions in a sequence that models must learn to capture for good performance.
- **masking** — a technique for preventing attention to certain positions (e.g., future tokens during decoding) by setting their weights to negative infinity.
- **multi-head-attention** — an attention variant that splits queries, keys, and values into h parallel heads with reduced dimensionality, allowing attention over different representation subspaces.
- **parallelism** — the ability to process multiple elements simultaneously, as opposed to sequential processing.
- **path-length** — the maximum number of sequential operations required for a signal to propagate between any two positions in a network.
- **positional-encoding** — an explicit representation of sequence position injected into token embeddings when the model lacks inherent position information.
- **regularization** — a technique applied during training to improve generalization by reducing overconfidence or controlling model complexity.
- **residual-connections** — a technique where layer input is added to layer output, enabling gradients to flow directly and allowing training of deeper networks.
- **self-attention** — an attention mechanism relating different positions within a single sequence, computing attention within the same set of elements.
- **sequence-modeling** — the task of understanding or predicting sequences, the domain covering tasks like machine translation, parsing, and language modeling.
- **transformer** — a neural architecture based primarily on stacked self-attention and feed-forward layers, without recurrence or convolution.
- **ablation** — a systematic study that removes or modifies components of a model to measure their individual contribution to performance.
- **architecture** — the high-level structure and composition of a neural network model.
- **benchmark** — a standard dataset or task used to evaluate and compare model performance.
- **constituency-parsing** — a natural language processing task of segmenting a sentence into grammatical constituents forming a tree structure.
- **cross-attention** — attention where queries and keys/values come from different sources, enabling one sequence to attend over another.
- **decoder** — the component of an encoder-decoder model that generates output, typically using attention over the encoder representation.
- **dimensionality** — the number of dimensions in a vector or embedding representation.
- **dot-product** — a mathematical operation computing the similarity between two vectors by multiplying corresponding elements and summing.
- **extrapolation** — the ability to generalize beyond the range of training data, e.g., to longer sequences than training.
- **generalization** — a model's ability to perform well on unseen data from the same distribution as training data.
- **label-smoothing** — a regularization technique that softens one-hot target labels by distributing probability mass to non-target classes.
- **learning-rate** — a hyperparameter controlling the step size of gradient updates during training optimization.
- **machine-translation** — a natural language processing task of automatically translating text from one language to another.
- **optimization** — the process of adjusting model parameters to minimize a loss function during training.
- **position** — the index or location of an element within a sequence.
- **position-wise** — applying a transformation independently to each position in a sequence, as in position-wise feed-forward networks.
- **scaling** — the process of adjusting the magnitude of values, often to stabilize numerical behavior or normalization.
- **state-of-art** — the best known performance achieved on a benchmark at the current time.
- **training** — the process of adjusting model parameters using a training dataset and an optimization algorithm.
