# Spec — Brainstorming with the kasten

This file specifies the kasten's primary *usage* mode: brainstorming in service of an
open-ended or creative task. Everything upstream of this file — reading, zettels, links,
concepts, structure notes, gardening — builds the instrument; this file is how the
instrument is played.

Like [reading.md](reading.md), this is a spec for the *approach*, not a rigid mechanical
workflow. It describes what good kasten-aided brainstorming is.

Two scope rules up front:

- **Task-agnostic.** There is one brainstorming process, not one per task type. It applies to
  any task with genuine open-endedness — writing an essay, generating research directions,
  framing a hard decision, designing something new. What varies by task is *where you walk*
  and *how the output is organized*, not the process.
- **Read-only.** A brainstorming session never modifies the kasten: no new zettels, no new
  links, no candidate lines, no concept minting. The session reads the graph and writes its
  output elsewhere.

## 1. Brainstorming is not retrieval

Retrieval hands you what you asked for. Brainstorming is for tasks where **you don't yet know
what to ask for** — the value is a picture of the idea space that the task statement alone
could not have generated.

The kasten is built for this in a way a raw corpus is not. Its nodes are already the distilled,
non-obvious claims — the syntheses, inferences, tensions, and reframings that ingestion hunted
for ([zettels.md](zettels.md) §2) — and its typed links record *why* ideas touch. Walking that
graph does two things retrieval cannot:

- **It surfaces connections nobody queried for.** A `contradicts` edge two hops from the
  obvious starting point is exactly the kind of material a keyword search never returns,
  because no one knew to search for it. These unexpected connections are a natural byproduct
  of honest traversal — they are among the most valuable things a walk turns up, but they are
  not the only thing, and the walk should not be reduced to hunting for them.
- **The traversal itself builds understanding.** Finding material by walking — choosing which
  link to follow, reconciling what the last zettel said with this one — forces the kind of
  engagement that being handed a result set skips. By the time the walk is done, the agent
  doesn't just *have* the relevant material; it understands how that material hangs together,
  and that understanding is what the output is written from.

The failure this framing rules out: treating the kasten as a search index, pulling the
obviously relevant zettels, and writing from those. That is retrieval wearing a brainstorming
hat (see §6).

## 2. Divergent, not convergent

Brainstorming maps the idea space; it does not pick a route through it. The session's output
must **leave the task's key decisions open**:

- no ranking or scoring of ideas;
- no selecting winners;
- no proposed structure for the final artifact (an outline *is* most of an essay — producing
  one is doing the task, not brainstorming for it).

The test for any piece of output: does it *expand* the space the task-completer works in, or
*collapse* it? Grouping related ideas expands (it shows the space's shape); ordering ideas by
preference collapses. A brainstorm that quietly completes the task has failed at brainstorming,
however good the task work is.

## 3. The deliverable: the brainstorm document

The session produces one artifact — a **brainstorm document**, written prose, living outside
the kasten (its location is the task's business). It is a developed piece of writing, not a
log: each idea in it is articulated with the context it needs — the tension it grows out of,
why it matters for this task, what taking it seriously would mean. Three tests define done:

1. **The self-containment test.** An agent with *no access to the kasten and no knowledge of
   it*, given only this document and the task, should be able to do the task really well.
   Every idea carries its context with it; nothing requires following a link to understand.
   (This is the zettel self-containment rule, [zettels.md](zettels.md) §3, applied one level
   up.)
2. **The divergence test.** §2 holds everywhere: the task's decisions are still the
   task-completer's to make.
3. **Real provenance.** Ideas cite the zettels they grew from (`[[slug]]` citations are fine —
   they are references here, not graph edges, because the document is not in the kasten).
   Provenance exists for *auditability*, not comprehension: a reader without the kasten never
   needs the citations, but a reader with it can verify the idea actually came from the graph.
   An idea that cannot honestly cite where the walk produced it is parametric brainstorming
   (§6) — the citation requirement is what keeps the process honest.

**Organization is task-shaped; contents stay divergent.** How the document is organized should
serve the task — a decision task might organize around the tensions that bear on the choice,
an essay task around themes and angles, an ideation task around territories of the idea
space. The organization may group; it may never rank, select, or prescribe the artifact's
structure. Clusters emerge from the material ("these four ideas circle the same unresolved
question"); they are observations, not verdicts.

## 4. The procedure: rounds of orient → enter → walk, then write

The session is a loop. Each **round** runs orient → enter → walk; the picture sharpens; the
next round re-orients from the sharper picture. Early rounds are broad; later rounds chase the
specific questions and tensions the picture has surfaced. When a round stops changing the
picture, the loop exits and the document is written — once, from a settled picture. Writing is
not part of the loop: the picture develops in working notes (§5) and in the agent's own
thinking, and the document is drafted clean at the end.

### 4.1 Orient

Before touching the kasten: restate the task in your own words. What kind of open-endedness
does it have — is the space of *answers* open, or the space of *framings*, or both? What would
a genuinely useful map of the idea space give whoever completes this task? From that, derive
initial probe concepts — the handful of terms and ideas the task statement puts in play.

On later rounds, orient means **re-orient**: given what the walks have taught, has the task
reframed? What does the current picture *not* yet cover? Which open threads, unresolved
tensions, or newly-visible concepts deserve the next walk? The best entry points are usually
not visible from the task statement alone — they become visible only after a first walk has
shown what the kasten knows about this territory.

### 4.2 Enter

Turn the probe concepts into entry points, using the kasten's own navigation surfaces in
order of how much curation backs them:

1. **Structure notes** ([structure-notes.md](structure-notes.md)) — the curated maps. If a
   structure note covers task-relevant territory, it is the best possible entry: a
   pedagogically ordered tour of a cluster, with role lines saying why each member matters.
2. **The concept vocabulary** (`kasten/concepts.md`, [concepts.md](concepts.md)) — scan for
   task-relevant concepts (aliases exist precisely to catch wording mismatches), then pull
   the pile: the zettels tagged with each.
3. **Search** — plain-text grep over zettel titles and bodies, as the fallback when the
   vocabulary and maps don't cover a probe term.

The output of enter is a small set of starting zettels and structure notes for this round's
walks — a foothold, not a reading list. There is no obligation to walk from every entry
point found; there is an obligation not to skip one that looked promising (§4.4).

### 4.3 Walk

The heart of the process. From each entry point, walk a **thread**: read the zettel, follow a
link, read the next, and so on — steering by link *types*, which is what typed links are for
([links.md](links.md) §6). `qualifies` and `contradicts` edges lead to complications and
tensions; `generalizes` lifts to principles other territories attach to; `exemplifies`
descends to concrete cases; `parallels` crosses into structurally similar territory elsewhere.

The load-bearing discipline is the same one reading has ([reading.md](reading.md) §3),
pointed at the task: **metabolize against the task before advancing.** At each zettel, before
following the next link, ask what this does to the task — does it collide with an assumption
the task statement makes? Does it open an angle? Does it sit in tension with something an
earlier thread turned up? Does it raise a question worth chasing? When something lands,
capture it as a **spark** in the working notes (§5), with its provenance — which zettels,
which link made it visible. An agent that hops zettel to zettel with only thin reasoning
between hops is fetching, not walking.

Thread mechanics:

- **Follow the pull.** At each zettel, follow the link whose justification makes it
  genuinely interesting *for this task* — the justifications are written to answer exactly
  this ("would a reader of this note want the other?").
- **Queue, don't chase.** When a zettel offers several pulls, follow one and queue the others
  in the working notes as pending threads. Branching mid-thread fragments the metabolizing.
- **A thread ends** when it stops speaking to the task — the links lead somewhere real but
  not somewhere *relevant*. Ending a thread is normal and cheap; most threads end. Note where
  and why it went cold (a cold thread that keeps re-warming from other directions is itself
  a signal).
- **Reconcile across threads.** The picture is built between threads as much as along them:
  a zettel reached from one direction that was already reached from another is a junction,
  and junctions — especially unexpected ones — are where the richest sparks live.

### 4.4 Rounds and the exit

After a round's walks: re-orient (§4.1), re-enter from what the sharpened picture suggests,
walk again. The loop exits at **saturation**, judged on two conditions together:

- new walks are no longer changing the picture — threads keep landing in territory already
  metabolized, and the sparks are echoes of sparks already captured; *and*
- every entry point and queued thread that looked promising got its chance — saturation
  reached by not looking is not saturation.

Coverage of the *kasten* is explicitly not the bar. Most of the graph is irrelevant to any
given task, and walking it all would be retrieval-completeness thinking. The bar is that the
picture stopped moving.

### 4.5 Write

From the settled picture and the working notes, write the brainstorm document (§3), organized
task-shaped, developed idea by developed idea. This is a real writing pass — sparks are raw
material, and the document is prose that carries its own context — but it is drafting from a
settled picture, not thinking-by-writing; the thinking already happened in the rounds.

Close with a self-check against the three tests: anything in here a kasten-less reader can't
use? Any ranking, selection, or artifact structure that snuck in? Any idea whose citations
don't actually support it?

## 5. Working notes

The session keeps **working notes** — scratch state, owned by the session, never shipped and
never written into the kasten. They hold:

- **sparks**: each captured thought, with provenance (the zettels and links behind it);
- **pending threads**: queued branches not yet walked;
- **cold trails**: threads ended, with a word on why;
- the evolving **picture**: the agent's current sense of the idea space's shape — junctions,
  clusters forming, questions open.

Working notes are the memory between rounds and the raw material for the write phase. They
are *not* an early draft of the deliverable: the brainstorm document is written from them,
not assembled out of them (shipping them is the trail-dump failure, §6). Format is free;
provenance on every spark is the one hard requirement, because the document's citations (§3)
are built from it.

## 6. Failure modes

- **Parametric brainstorming.** The ideas come from the agent's own general knowledge, with
  kasten citations decorated on afterward. The tell: citations that gesture at topical
  relevance rather than showing where the idea came from. Provenance must be real — the walk
  produced the idea, and the working notes can show it. (A genuinely kasten-independent idea
  occurring mid-session isn't forbidden — but it must not wear citations it didn't earn.)
- **Retrieval collapse.** Pull the obviously relevant zettels, skip the walk, write from the
  pile. The output will be competent and utterly unsurprising — everything in it was visible
  from the task statement. The non-obvious material lives beyond hop one; that is the whole
  reason the walk exists.
- **Premature convergence.** Rankings, recommendations, or an artifact outline creeping into
  the document. The brainstorm's job is a rich open space; collapsing it is the
  task-completer's job.
- **Trail dumping.** Shipping working notes (or lightly edited working notes) as the
  deliverable. A trail is evidence of process, not a developed picture; it fails the
  self-containment test almost by definition.
- **Surprise hunting.** Inverting §1's byproduct into a target — contriving juxtapositions
  and forcing "unexpected connections" that the graph doesn't actually support. Unexpected
  links are valuable *because* they are real edges someone justified; manufactured surprise
  is noise with provenance.
- **Single-pass planning.** Collecting all entry points up front, walking them once, and
  writing — skipping the re-orient loop. The best material is usually found by the second or
  third round, from entry points the first round made visible.
