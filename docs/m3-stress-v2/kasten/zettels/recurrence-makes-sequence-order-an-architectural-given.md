---
type: zettel
concepts: [recurrence, sequential-computation, positional-encoding]
created: 2026-06-30
kind: synthesis
---

# Recurrence makes sequence order an architectural given; removing it makes order an explicit, injected choice

Recurrent sequence models compute a hidden state at each position as a function of the previous
hidden state and the current input, so position order is baked into the computation graph itself
— there is no way to process position 5 without having already processed positions 1 through 4 in
sequence. This is what makes recurrent computation inherently sequential and hard to parallelize
within a training example. Dropping recurrence in favor of an architecture (like self-attention)
that processes all positions independently and in parallel removes that order-by-construction
property — but order information does not disappear from the task, only from the architecture. It
has to be reintroduced explicitly, as an added signal (e.g. a positional encoding summed into the
input embeddings) rather than arising for free from the shape of the computation. The architectural
trade is: pay for explicit position injection, in exchange for removing the sequential dependency
that blocks within-example parallelism.

## Links

- supports [[self-attention-trades-quadratic-cost-for-constant-path-length]] — this framing of recurrence-vs-order is the structural reason removing recurrence is attractive enough to be worth that cost trade in the first place.
- generalizes [[sinusoidal-positional-encoding-lets-relative-position-be-a-linear-function]] — the sinusoidal scheme is the concrete instance of the explicit-injection requirement this note names.
- qualified-by [[fixed-size-state-vs-full-context-storage-is-the-attention-recurrence-efficiency-axis]] — adds that recurrence's fixed-size state is also why its long-range effectiveness is capped, a cost beyond the sequential-order/parallelism tradeoff this note frames.

## Sources

- [[attention-is-all-you-need#^aiayn-03]]
- [[attention-is-all-you-need#^aiayn-05]]
- [[attention-is-all-you-need#^aiayn-28]]
- [[attention-is-all-you-need#^aiayn-29]]
