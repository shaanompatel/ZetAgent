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
time. The threshold is a tunable knob — refine it from M4 stress results (debt accumulating between
gardens argues for more frequent; thrash/no-op gardens argue for less). On the current 5-doc /
37-zettel Phase-A kasten, the first garden is run **on demand**.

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
6. **Structure notes** (Decision #17, §5–6 below). Detect persistent clusters from the kasten
   graph; create/curate the MOCs; drain each MOC's `## Candidates` section under the dilution
   guard.
7. **Orphan audit.** Zettels with no links in either direction → find homes or flag.
8. **Commit.** `garden: <summary>` + tag `garden-<n>` ([versioning.md](versioning.md)). The commit
   message is the gardening record; the diff is the detail.

## 5. Cluster-detection signal (deterministic; for structure notes and dedup)

The **structural successor to the `≥2 shared concept tags` near-duplicate signal** (M3 finding B4),
computed by the validity/health script over the link graph — replacing a noisy tag-overlap count
(261 pairs at 37 zettels) with structural locality.

A **candidate cluster** is a set of zettels that is:
- **≥5 zettels**, and
- **link-dense among themselves** — each member links to **≥2 other members** within the set
  (a connected, internally-linked subgraph, not just a shared tag), and
- **persistent** — not composed entirely of zettels from the current garden's delta (the cluster
  existed before this pass; this preserves the laziness rule — no minting from a single ingest).

A practical v1 derivation (inspectable, no clustering library): for each concept tag (and frequent
tag-pair), gather its zettels; within that set count intra-set links; emit the set as a candidate
when it meets the ≥5 / each-links-to-≥2 / persistent test. The exact density threshold is a tunable
knob from M4 runs. The same signal feeds dedup (§4): two zettels that are structurally adjacent
*and* tag-overlapping are far stronger duplicate candidates than tag-overlap alone.

Gardening reviews each candidate cluster → create or extend a structure note, or ignore it.

## 6. Structure-note maintenance

Per [structure-notes.md](structure-notes.md):
- **Create** a MOC for a qualifying cluster, `prompted-by:` citing the recomputable graph signal
  (counts, density, shared concepts, persistence) — never a brain observation.
- **Drain `## Candidates (unreviewed)`.** Ingestion appends non-wikilink proposals there (§
  structure-notes.md). For each: **promote** to a curated `- [[member]] — <role>` line under the
  **dilution guard** (a true cluster member, not a metaphorical/thematic stretch — the run's
  `latentmoe`/`mtp` over-attraction), or **remove** it. No candidate survives a garden undrained.
- **Re-check** existing curated members still belong (prune stretch members); refresh `prompted-by:`
  if the cluster moved.

Gardening is the *only* writer of curated MOC content.

## 7. What gardening must not do

- **Touch the brain** (Decision #18) — brain upkeep is the consolidation pass's.
- **Ingest** new documents, or rewrite a literature note's source content.
- **Mint a structure note from a single ingest's in-the-moment view** — clusters must be
  graph-derived and persistent.

Note: there is no contradiction-backlink materialization duty — `contradicts` is an ordinary
symmetric bidirectional link, materialized at both ends when created (Decision #5R).
