---
type: zettel
concepts: [hardware-aware-algorithm, selectivity, state-space-model]
created: 2026-06-30
kind: synthesis
---

# A hardware-aware parallel scan recovers selective state space models' efficiency by minimizing GPU memory IO, not by minimizing FLOPs

Making a state space model's parameters input-dependent (selective) breaks its equivalence to a fixed convolution kernel, removing the cheap computation path prior models relied on and forcing computation back to an explicit recurrence over the sequence — a path whose large intermediate state (the full hidden state at every timestep, far bigger than the model's input or output) would normally be expensive to materialize and move through GPU memory. The fix recovers efficiency from a different direction than the convolution shortcut did: most GPU operations besides matrix multiplication are bottlenecked by memory bandwidth, not by the number of floating-point operations, so the small selective parameters are loaded once into the GPU's fast on-chip memory, the discretization and recurrence are both computed there without writing the large intermediate state back out, and only the final output is written to slower main memory. The sequential dependency of the recurrence itself is separately handled with a parallel scan algorithm, and the intermediate states needed for backpropagation are recomputed during the backward pass rather than stored, trading extra computation for avoiding memory traffic. The result is that selectivity's efficiency cost is paid back not by doing less work, but by moving less data — the same insight (minimize memory IO across the hardware hierarchy, not FLOPs) that underlies fused, IO-aware attention implementations.

## Links

- qualifies [[selectivity-makes-ssm-parameters-functions-of-the-input]] — names the cost selectivity introduces (loss of the convolutional shortcut) and what specifically pays it back.

## Sources

- [[mambda#^mamba-39]]
- [[mambda#^mamba-41]]
- [[mambda#^mamba-42]]
- [[mambda#^mamba-43]]
