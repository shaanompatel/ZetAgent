# Spec — Zettels

A zettel is the kasten's unit of world-knowledge: **one atomic claim, in the agent's own
words, that the agent is willing to assert, source, and link.** Quote-free, always. This file
is the most important in the spec — most failure modes are zettels that are too shallow, too
broad, or not self-contained.

## 1. What a zettel is *for*

The kasten's value is connections and synthesis, not factual coverage (raw documents stay
cheap to re-read; the kasten is a connection layer over them). So the test
of a zettel is not "is this true and from the source?" but **"is this a thought worth linking
to?"**

A zettel captures an interesting or important **idea or question** — whether it comes from the
**author** or from your **own critical reading**. The distilled kind is usually the author's, but
it must still carry a point worth thinking about, not merely any sentence the source happens to
state. The richer kinds (synthesis, inference, reframing, connection, tension) are often *yours* —
they come from harnessing curiosity and critical thinking on top of what you read. A genuine open
question is legitimate zettel content too, stated as an atomic claim about what is unresolved
(kind (f)).

A zettel that merely compresses one sentence of the source into the agent's words is barely
distinguishable from its literature note minus the citation. Those *distilled-claim* zettels
are legitimate and necessary — they are the nodes the richer notes connect — but **a kasten
made only of them has failed**, even if every one is accurate. It is an indexed paraphrase of
the corpus, not a knowledge structure. The agent must also produce zettels that *think*.

## 2. Kinds of zettel

Not a rigid taxonomy — a checklist of the altitudes a healthy kasten spans. Ingestion should
produce a mix; an ingestion that yields only kind (a) is under-performing.

a. **Distilled claim** — a single durable claim the source makes, restated atomically.
   *"Self-attention connects all positions in a constant number of hops."* The baseline.

b. **Synthesis** — a claim that combines several source points into one none states verbatim.
   *"Removing recurrence converts sequence order from an architectural given into a learned
   representation choice."* (Built from: recurrence encodes order via state updates; dropping
   it forces explicit positional encoding; sinusoidal and learned encodings perform alike.)

c. **Inference / interpretation** — a claim the agent draws *beyond* what the source asserts,
   from evidence in it. Must be marked as inference (see §5). *"Dot-product similarity is a
   fragile compatibility primitive"* — inferred from the √d_k fix plus the d_k ablation plus
   the authors' own hedge that a better compatibility function may help.

d. **Reframing / abstraction** — lifting a specific mechanism to a general principle future,
   unrelated documents can attach to. *"Content-addressing trades locality for
   distance-invariance."* These are the highest-leverage zettels: they are where
   cross-document links will later anchor, because they are written at a generality other
   sources can meet.

e. **Connection** — a claim whose *content* is a relationship between ideas (often from
   different sources). Distinct from a link: the relationship is important enough to be a
   node, not just an edge. *"State-space recall limits and attention's KV-cache growth are the
   same memory-capacity tradeoff seen twice."*

f. **Tension / open question** — articulating an unresolved conflict between claims, or an
   unanswered question the material raises. *"Whether distance-invariance or locality is the
   better default for sequence modeling is unsettled: attention discards locality and re-injects
   position; convolution keeps it and pays in path length."* Use `kind: tension` for a conflict
   between claims and `kind: open-question` for an unresolved question (e.g. *"whether dot-product
   is the right compatibility measure for attention is untested"*); they share this altitude and
   both count as tension-present health signals (links.md §5).

**The richness bar:** before writing a zettel, ask *what does this add beyond the literature
note it came from?* If the honest answer is "nothing — it's the same sentence without the page
number," either elevate it (abstract it, connect it, draw the inference it enables) or leave
the content in the literature note and don't make a zettel. New evidence about an existing
claim is usually better as a *link* to the existing zettel than as a near-duplicate node.

**The relevance bar (against noise):** a zettel must earn its place by being **central to the
source or genuinely interesting/non-obvious**. Atomic + true + sourced is *not* sufficient — an
obvious or incidental statement that happens to meet those tests is still noise, and a kasten
full of obvious statements is messy and hard to use even if every note is "correct." When in
doubt: would this claim be worth surfacing to someone who knows the field? If not, it belongs in
the literature notes, not the kasten.

**Prioritize the non-obvious kinds.** The kinds that say something the source does *not* state
outright — `reframing`, `synthesis`, `inference`, `tension`, `connection` — are the kasten's
highest-value output and should be actively hunted, not stumbled into. Start pass-2 harvesting by
asking "what is the interesting/non-obvious claim here?" before walking the notes for distilled
ones. An ingestion that produces only distilled zettels usually means the synthesis the document
enables went unfound — a prompt to look again, not a quota to fill.

**No quota — let the material set the count.** There is no minimum or maximum number of zettels
per document; the count follows the genuine insights, ideas, and questions the source raises (a
rich document yields many, a thin one few — [ingestion.md](ingestion.md) §1). Do not manufacture
zettels to a number, and do not cap them.

**But don't overlook central machinery.** Prioritizing rich notes does *not* mean skipping a
source's core mechanisms without a thought. A reader of the kasten should come away with a
faithful picture of what the source is about, so if a central, load-bearing idea prompted no
zettel, look again — did nothing about it seem worth saying? A distilled zettel for
central-but-not-thrilling machinery is correct and expected. But this is a *prompt*, not a quota:
if a central mechanism genuinely raises no point worth linking to, leaving it in the literature
notes is fine. (Concretely: the Transformer's decoder — causal masking, the
train-time/inference-time asymmetry — is central machinery worth a second look; the training
recipe is operational detail that needn't become a zettel.) The relevance bar excuses skipping
the *peripheral and the obvious*; central machinery just earns a deliberate glance, not an
automatic node. See the coverage prompt in [ingestion.md](ingestion.md) §1 step 1.

## 3. Self-containment (non-negotiable)

A zettel must be fully understandable **on its own**, by a reader who has not seen the source,
the literature notes, or any linked zettel. Links enrich; they are never required reading for
the claim to make sense.

Requirements:

- **State the claim and enough context to grasp it.** Do not offload comprehension onto links
  ("as shown in [[X]], this means…"). If understanding the zettel requires first reading
  another note, fold the needed context in.
- **No dangling references.** A zettel must never point at something the reader cannot see from
  the zettel: "(Figures 3–5)", "see Table 2", "as described above", "the equation below",
  "in the diagram". These are artifacts of the source that leak into the note. **The fix is
  usually to cut the reference, not to add a crutch** — if the figure's content matters, state
  the content in words; if it doesn't, delete the pointer. A reference is dangling whenever the
  thing referred to lives outside the kasten.
- **State scope conditions; do not let a scoped finding sound universal.** This is the subtler
  and more dangerous failure. Much of a source's evidence holds only under conditions — a
  specific task, dataset, model size, regime — yet the natural distillation drops the condition
  and the claim reads as a law of nature. "Attention heads specialize on distinct linguistic
  tasks" is really "...in transformer models trained for machine translation"; "parallelism
  makes the model faster" is really "...at training time." If a claim's support is
  conditional, the **condition is part of the claim** and must be in the zettel. Over-general
  claims are not just imprecise — they manufacture false links later, when an unrelated document
  appears to connect to a universal claim that was never actually universal. When unsure whether
  a finding generalizes, scope it to what the evidence shows and let a future document earn the
  generalization (often as its own `generalizes` zettel).
- **Gloss non-common terms briefly.** A term not in common knowledge and not in
  `concepts.md` should be defined in a clause. Spell out a metric or symbol the first time it
  carries weight (e.g. say "BLEU, a machine-translation quality score" rather than bare "BLEU").
- **No source-deixis in the prose.** Avoid "this paper shows," "the authors argue," "as
  described above." The claim stands as a claim; attribution lives in `## Sources`, not the
  body. (Exception: when *whose* claim it is is part of the content — e.g., a position a named
  school holds, or an inference the agent is explicitly owning, §5.)
- **The test:** if this were the only note a reader ever saw, would they come away
  understanding the idea *and its scope*, with nothing they cannot follow? If not, it is not done.

Self-containment is what lets traversal work: an agent following a link lands on a node it can
use immediately, without unwinding a chain of dependencies — and without being misled about how
far the claim reaches.

## 4. Atomicity

One claim per zettel. Signs it is going wrong:

- The title needs an "and," or names a topic rather than asserting something
  (`attention.md` ✗; `attention-is-content-addressing.md` ✓).
- The body holds more than one idea that could be linked to independently — split it; each
  fragment becomes a zettel, possibly linked to its siblings.
- The note is accreting sections. Zettels have exactly the sections in §6.
- You are tempted to *edit* it when reading a new document. New evidence is a new zettel that
  `extends` or `contradicts` the old one (§5 immutability), not an edit.

Atomicity is what makes claims have natural boundaries and dissolves the
merge/split pathology of topic pages.

## 5. Inference, ownership, and honesty

Kinds (c) and parts of (b), (d), (f) go beyond what the source literally says. This is wanted —
but it must never be laundered as if the source said it.

- An inferential claim names its status in the body: *"This suggests…," "By extension…,"* or a
  short `> agent inference:` aside. The reader must be able to tell what the source asserted
  from what the agent concluded.
- The `## Sources` of an inferential zettel cite the literature-note blocks the inference rests
  on, not a span that "says" the claim (there isn't one). This is honest provenance: *here is
  the evidence; the conclusion is mine.* Often the inference already exists as a reader note (a
  `> question:`/`> connection:`/`> agent inference:` aside) recorded during reading — the zettel
  elevates it; cite that reader-note block alongside the source blocks it rests on.
- This is the structural defense against the worst-case kasten (impressive but subtly
  unreliable): a reader can always separate corpus-grounded claims from agent reasoning.

## 6. File format

Filename = the claim, kebab-case (see §7). File:

```markdown
---
type: zettel
concepts: [content-addressing, path-length]   # 2–5 canonical tags from concepts.md
created: 2026-06-12
kind: reframing                                # one of: distilled | synthesis | inference | reframing | connection | tension | open-question
---

# Content-addressing trades locality for distance-invariance

3–10 sentences elaborating the single claim, in the agent's own words, self-contained (§3).
No quotes — ever. No second claim. May give context ("in sequence models…") but must not
drift into topic-summary prose. Mark any inference as such (§5).

## Links

- extends [[older-claim-title]] — one sentence: *what this adds to that*, from this note's side.
- contradicts [[other-claim-title]] — one sentence: *the incompatibility*.
- extended-by [[newer-claim-title]] — (inverse link, written here when that newer note linked in) one sentence from this note's side.

## Sources

- [[attention-is-all-you-need#^aiayn-11]]
- [[attention-is-all-you-need#^aiayn-18]]
```

Rules:

- **H1 restates the claim** in natural prose — the filename's readable twin.
- **`kind:`** records which of §2's altitudes the zettel occupies. Purpose: a one-grep health
  signal. A `kind:` distribution that is overwhelmingly `distilled` is the shallow-kasten
  warning (companion to the `parallels`-rate and orphan-rate signals). Not a straitjacket — a
  zettel may genuinely occupy two altitudes at once (e.g. a claim that both synthesizes several
  notes and names a tension). Record the dominant kind first; if two are truly co-equal, `kind:`
  may be a list (`kind: [synthesis, tension]`), dominant first. Health-signal counts use the
  first entry.
- **`## Links`** — see [links.md](links.md). Holds both outbound links (written here at
  creation) and inbound/inverse links (appended here when a later note links to this one —
  bidirectional). Each line: `- <relation> [[target]] — <justification>.`
- **`## Sources`** — block-references into literature notes. The provenance chain
  (zettel → literature block → document span). Every corpus-derived zettel cites ≥1 literature
  block; a sourceless zettel is not *invalid* (a task-time/eureka zettel may have no corpus
  span), but the validator surfaces it as a health flag, because during an ingestion run a
  corpus-derived zettel with no source is almost certainly a mistake. For inferential zettels,
  cite the evidence blocks the inference rests on (§5) —
  these may include a *reader-note* block (the marked thought the zettel elevates), cited
  alongside the source-note blocks that ground it.
- **`concepts:`** — only canonical tags from `concepts.md`; a tag not in the vocabulary is invalid.

## 7. Naming convention (load-bearing for dedup)

The filename is a **complete declarative assertion**, subject + predicate:

- `attention-is-content-addressing.md` ✓ — a claim.
- `attention.md` ✗ — a topic. `notes-on-attention.md` ✗ — not a claim.
- Use **canonical terms from `concepts.md`** wherever one exists for what the claim mentions.
  This is what makes `ls kasten/zettels/` a real dedup surface — it reads as an inventory of
  what the kasten asserts, in controlled vocabulary.
- Target ≤ 9 words. If the claim doesn't fit, it is probably not atomic — split it.
- Lowercase a–z, digits, hyphens only.

## 8. Immutability

- The **claim** — H1 and body — is fixed once written. New evidence or refinement is a new
  zettel linked to this one, never an edit. This keeps claims stable link targets.
- The **`## Links` section is (mostly) append-only**: it grows as later notes link in (bidirectional
  linking writes the inverse here). Appending a link line is not a claim edit. 
- The **`concepts:` tag list may be appended to by the mint-time backfill sweep** ([concepts.md](concepts.md)):
  when an ingesting agent mints a new concept, it retags qualifying existing zettels with that
  concept immediately, rather than leaving the kasten under-tagged until the next garden. Like a
  link append, this is additive metadata, not a claim edit.
- **Beyond these two append-only cases, the sole exception is gardening** (merge of confirmed
  duplicates, correction of a broken link, fixing an invalid tag). Gardening is the one sanctioned
  editor of a zettel's claim.
