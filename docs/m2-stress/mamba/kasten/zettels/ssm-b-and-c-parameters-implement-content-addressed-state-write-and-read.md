---
type: zettel
concepts: [selective-ssm, content-addressing, state-space-model]
created: 2026-06-18
kind: connection
---

# SSM B and C parameters implement content-addressed state write and read

In a selective SSM, the B and C parameters play asymmetric but complementary roles that together constitute a content-addressed memory operation. B (now an input-dependent projection) controls whether and how strongly the current input x_t is written into the hidden state h_t — it gates the write operation based on the content of the current token. C (also input-dependent) controls whether and how strongly the hidden state h_t is read into the current output y_t — it gates the read operation. This structure is functionally analogous to a soft external memory system (such as a Neural Turing Machine), where a write head and a read head are both addressed by content rather than position. The key difference is that Mamba's memory is implicit (the recurrent state), not a separate differentiable memory bank, and the addressing is through linear projections rather than attention-based cosine similarity. The practical effect is that the model can selectively commit certain inputs to memory and selectively recall from memory based on input context — the two operations required for tasks like induction heads (write the first bigram occurrence; read back when the first element reappears).

> agent inference: This framing suggests that selective SSMs are an implicit, fixed-size content-addressed memory, while Transformers (via attention + KV cache) are an explicit, unbounded content-addressed memory. Both do content addressing; the difference is whether the memory store is bounded and implicit versus unbounded and explicit.

## Links

- exemplifies [[sequence-modeling-is-context-compression-under-a-capacity-constraint]] — the B/C mechanism is where the selective compression happens: B decides what enters the state; C decides what is extracted; together they determine how well the fixed-size state serves the task.
- extends [[ssm-selection-mechanism-generalizes-rnn-forget-gate]] — the Δ gate theorem covers the write/forget dynamic of the state; B and C extend selectivity to the specific input write and state read operations, providing finer-grained content-addressing beyond what Δ alone does.

## Sources

- [[mambda#^mam-45]]
- [[mambda#^mam-46]]
- [[mambda#^mam-27]]
