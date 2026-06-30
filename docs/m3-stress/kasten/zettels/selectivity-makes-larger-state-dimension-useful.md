---
type: zettel
concepts: [state-space-model, selectivity, context-compression]
created: 2026-06-22
kind: distilled
---

# Selectivity is what makes a larger SSM state dimension improve performance

Increasing the state dimension N of a structured SSM — expanding the capacity of the latent state that summarizes sequence history — produces a large performance improvement only when the SSM parameters B and C are also selective (input-dependent). With constant (LTI) B and C, increasing N from 1 to 16 yields negligible perplexity improvement despite increasing parameter count by roughly 1%. With selective B and C, the same increase in N yields over 1.0 points of perplexity improvement. This is because a larger state is only useful if the model can decide what to put in it: an LTI model accumulates all past inputs uniformly into the state, so a larger state just accumulates more noise at equal weight; a selective model can use a larger state to maintain a richer compressed summary of what actually mattered. The ablation result directly validates the compression-with-selectivity principle: capacity alone is not enough — the model must also know how to use it.

## Links

- exemplifies [[sequence-modeling-is-context-compression-under-a-capacity-constraint]] — usable state capacity is one concrete case of the compression bound the general claim names; capacity without selectivity does not improve compression quality.
- supports [[selectivity-breaks-the-global-convolution-form-of-ssms]] — the ablation shows that the payoff for accepting the engineering cost (losing the convolution form) is real: selectivity unlocks state capacity in a way LTI cannot.
- supports [[selective-ssms-match-transformer-quality-at-linear-time-complexity]] — the ablation result showing selectivity unlocks state capacity is part of the evidence base for why Mamba achieves Transformer-quality performance.

- qualified-by [[ssm-bounded-state-cannot-precisely-retrieve-exact-in-context-associations]] — selectivity enables useful compression but does not solve exact retrieval: even with selective parameters, the recurrent state is a continuous superposition that cannot precisely recover individual in-context associations as the phonebook entries grow.

## Sources

- [[mambda#^mamba-52]]
- [[mambda#^mamba-53]]
