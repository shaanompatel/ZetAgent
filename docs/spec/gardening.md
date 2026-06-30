# Spec — Gardening (M4)

The kasten upkeep pass. Gardening is the **one sanctioned editor of existing zettels** beyond
append-only link additions ([zettels.md](zettels.md) §8), and the **sole author/curator of
structure notes** ([structure-notes.md](structure-notes.md)). It runs periodically (and on demand)
to keep a *growing* kasten valid, well-linked, well-tagged, and navigable.

**Scope: the zettelkasten only — gardening never touches the brain** (Decision #18). Brain upkeep
(tier-1 cap, tier-2 merge, the promotion sweep) belongs to the **consolidation pass**
([brain.md](brain.md)), so gardening runs fully whether or not a brain is ever built. Gardening is
the **next milestone (M4)**, pulled ahead of brain/usage because the now-multi-document kasten
needs upkeep before the bulk-ingestion push.

## 1. The validator is the backbone; gardening is the judgment

Two cadences cooperate:

- **The validator** ([validity-script.md](validity-script.md)) runs **every ingest** as the
  pre-commit gate (deterministic, no LLM-as-judge — Decision #12). Continuous graph validity is
  therefore already guaranteed at commit time; a committed state is always valid.
- **The gardening pass** runs **periodically and on demand** and does the work the validator
  *cannot*: the judgment calls (merges, structure notes, concept decisions, link-quality repair)
  that act *on* the validator's findings and health signals.

Gardening never replaces the validator; it consumes its output.

## 2. Cadence

Default trigger: **every ~10 ingested documents** since the last garden (matching the
consolidation cadence), **or ~50 new zettels, whichever comes first**; plus **on demand** at any
time. The threshold is a tunable knob (debt accumulating between gardens argues for more frequent;
thrash/no-op gardens argue for less).

## 3. Diff-driven scoping

Gardening is **diff-driven** ([versioning.md](versioning.md)). Its first move is to read the diff
since the last `garden-<n>` tag — the new/changed zettels, links, and concept tags ingested since.
That delta is the primary work surface, which keeps the pass sublinear in kasten size (M3 finding
B3). Genuinely global checks (orphans, relation distribution, cluster detection) still run over the
whole graph, but cheaply — off the validator's health signals, not a fresh full read.

## 4. The pass (ordered)

Order matters: establish a valid, well-linked graph first; tags next; structure notes last (they
read a clean graph).

1. **Scope.** `git diff garden-<last>..HEAD`; list the delta.
2. **Validity & integrity.** Run the validator; it must be clean. Repair anything it flags,
   including the misplaced/duplicated-justification class (M3 finding B2) once the validator
   detects it (§ validity-script.md additions).
3. **Linking audit.** Beyond the validator's bidirectional/inverse checks: sample links for the
   [links.md](links.md) §4 quality bar (specific justification, most-accurate relation); watch the
   **`extends` monoculture** and **`parallels` rate** health signals; repair lazy/forced links
   (a removed forced link is a valid outcome — *no link beats a forced link*).
4. **Dedup / near-duplicate merge.** Review the structural near-duplicate candidates (§5). For a
   confirmed duplicate: merge bodies, keep the better title, grep and rewrite all inbound links to
   the survivor, delete the loser. **The one sanctioned note-deletion path.** This is also the
   embedding-index trigger watch (Decision #7/#10): if structural grep is shown to miss semantic
   duplicates, build the index.
5. **Concept / tag hygiene** (Decision #16). Prune concepts that tag zero or one zettel; **split or
   retire over-broad tags** (a tag on most of the kasten — e.g. `sequence-modeling` at 24/37);
   merge synonyms (re-tag); flag drifted definitions. **Run the backfill sweep** on every
   vocabulary change so it reaches retroactively across existing zettels (grep aliases, re-tag).
6. **Structure notes** (Decision #17, §5–6 below). Identify hub topics from the kasten graph (§5);
   create/curate the MOCs; drain each MOC's `## Candidates` section under the dilution guard.
7. **Orphan audit.** Zettels with no links in either direction → find homes or flag.
8. **Re-validate, then commit.** Gardening edits (merges, re-tags, new links/MOCs) can themselves
   introduce errors, so **run the validator again** ([validity-script.md](validity-script.md)) and
   make it pass before committing — the garden commit is validator-gated exactly like an ingest
   commit. Then commit: `garden: <summary>` + tag `garden-<n>` ([versioning.md](versioning.md)).
   The commit message is the gardening record; the diff is the detail.

## 5. Identifying structure-note (hub) candidates

A structure note covers a **hub topic** — a body of claims a reader would want to navigate
together. It is the home of **topical co-membership**, explicitly *including* claims that share a
topic but carry no honest pairwise link ([structure-notes.md](structure-notes.md)). So detection
**cannot require dense interlinking** — that would exclude exactly the un-linked co-members a
structure note exists to gather. Link structure is **corroborating evidence, not a gate.**

The validity/health script *surfaces* candidate hub topics; gardening *judges* whether each is a
coherent topic worth a navigation note. Converging signals (none individually required):

- **Shared concept tags** — the primary topical grouping. A concept, or concept combination,
  carried by a substantial set of zettels (roughly ~5+, enough that navigation adds value) is a
  candidate hub topic.
- **A high-degree hub zettel** — an abstraction zettel many others link to; its neighborhood is a
  natural structure-note seed (M3 found hub zettels are the retrieval substrate).
- **Link structure, as corroboration** — interlinking among the group strengthens the case and
  helps *split an over-broad tag* (e.g. a tag carried by most of the kasten) into the coherent
  sub-topics its interlinked sub-neighborhoods reveal. Sparse linking does **not** disqualify a
  genuine topical grouping.

Gardening then decides: is this a coherent topic worth a note — not an over-broad catch-all, not a
too-small pair? **A single rich document can produce a hub-worthy topic on its own**; there is no
requirement that members span multiple ingests. The laziness rule is satisfied by *gardening*
(not the ingesting agent) making the call from the graph after the fact — never preemptively, and
never from an ingest's in-the-moment view. The **dilution guard** ([structure-notes.md](structure-notes.md))
still applies: a member must genuinely belong to the topic, not be pulled in by a metaphorical
resemblance.

This grouping also informs **dedup** (§4): zettels that share concepts *and* sit structurally
adjacent are stronger near-duplicate candidates than tag-overlap alone — replacing the noisy raw
`≥2 shared concept tags` near-duplicate count (M3 finding B4, 261 pairs at 37 zettels) with a
locality-aware signal.

## 6. Structure-note maintenance

Per [structure-notes.md](structure-notes.md):
- **Create** a MOC for a qualifying hub topic, `prompted-by:` citing the recomputable graph signal
  (shared concepts, member count, and the link structure that corroborates the grouping) — never a
  brain observation.
- **Determine membership by the gardener's own investigation — not just the candidate queue.** The
  primary source of members is gardening *reading the graph itself*: the hub topic's concept
  grouping and the hub zettel's neighborhood (§5). The gardener adds members it finds this way that
  no ingest ever flagged. The ingestion `## Candidates` queue is a **supplementary convenience, not
  the driver** of what a structure note contains.
- **Drain `## Candidates (unreviewed)`.** Ingestion appends non-wikilink proposals there (§
  structure-notes.md). For each: **promote** to a curated `- [[member]] — <role>` line under the
  **dilution guard** (a true topic member, not a metaphorical/thematic stretch — the
  `latentmoe`/`mtp` over-attraction failure), or **remove** it. No candidate survives a garden
  undrained.
- **Re-check** existing curated members still belong (prune stretch members); refresh `prompted-by:`
  if the topic moved.

Gardening is the *only* writer of curated MOC content, and authors it from the graph — the
candidate queue only feeds it suggestions.

## 7. What gardening must not do

- **Touch the brain** (Decision #18) — brain upkeep is the consolidation pass's.
- **Ingest** new documents, or rewrite a literature note's source content.
- **Mint a structure note from an ingesting agent's in-the-moment view** — hub topics are
  identified by *gardening* from the graph after the fact (a single rich document may still warrant
  one; what is barred is the ingesting agent asserting it, not single-document origin).

Note: there is no contradiction-backlink materialization duty — `contradicts` is an ordinary
symmetric bidirectional link, materialized at both ends when created (Decision #5R).
