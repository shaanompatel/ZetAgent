---
type: zettel
concepts: [attention, sequence-modeling, transformer]
created: 2026-06-22
kind: [distilled, synthesis]
---

# LatentMoE improves accuracy per inference cost by projecting into a smaller latent space before routing, freeing capacity to scale expert count

Standard Mixture-of-Experts (MoE) architectures maximize accuracy per FLOP (compute efficiency) but do not optimize accuracy per parameter — a metric that determines memory footprint, memory bandwidth cost of reading expert weights, and all-to-all communication volume in distributed inference. In low-latency serving, the dominant cost is reading expert weight matrices of size d×m (hidden dimension × FFN intermediate dimension) from DRAM; in throughput-oriented serving, the dominant cost is all-to-all routing, whose volume scales as d×K (hidden dimension × number of active experts). Both bottlenecks share d as the key variable. LatentMoE (Elango et al., 2026) exploits this: tokens are projected from the full hidden dimension d into a smaller latent dimension ℓ via a learned down-projection before routing and expert computation; after experts run in the latent space, outputs are projected back to d via an up-projection. This reduces per-expert weight loads and all-to-all traffic by factor d/ℓ. The savings are reinvested by scaling both total expert count N to N' = N·(d/ℓ) and active experts per token K to K' = K·(d/ℓ) — exponentially expanding the expert combination space while holding inference cost approximately constant. Quality is preserved because the effective nonlinear budget K·m is maintained (m, the FFN width, is kept fixed), and non-routed computations — the routing gate, shared experts, and non-expert layers — remain in full dimension d, avoiding accuracy loss from unnecessarily compressing these components. The result is higher accuracy at the same or lower inference cost compared to standard MoE designs. In Nemotron 3 Super (120B total, 12B active), LatentMoE enables 512 total experts with top-22 routing, a configuration impractical with standard MoE under the same inference budget.

## Links

- exemplifies [[sequence-modeling-is-context-compression-under-a-capacity-constraint]] — LatentMoE is an instance of the general principle that bounded compute budgets can be made more productive by compression: projecting into a lower-dimensional latent space before routing is context-like compression applied to the token representation within each MoE layer, allowing more expert combinations at the same communication cost.

## Sources

- [[nemotron#^nem-13]]
- [[nemotron#^nem-14]]
- [[nemotron#^nem-15]]
- [[nemotron#^nem-16]]
- [[nemotron#^nem-08]]
