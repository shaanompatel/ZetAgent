# Spec — Gardening

Maintenance pass (scheduled or on-demand). Gardening is the **one sanctioned editor of existing zettels** beyond
append-only link additions ([zettels.md](zettels.md) §8), and the **sole author/curator of
structure notes** ([structure-notes.md](structure-notes.md)).

**Scope: the zettelkasten only — gardening never touches the brain** (Decision #18). Brain upkeep
(tier-1 cap by demotion, tier-2 merge, the promotion-rule sweep) belongs to the **consolidation
pass** ([brain.md](brain.md)), not here, so gardening runs fully whether or not a brain is ever
built. Gardening is the **next milestone (M4)** — pulled ahead of the brain and usage milestones
because the now-multi-document kasten needs upkeep before the bulk-ingestion push. It is invokable
**on demand**, not only on a schedule.

Duties:

- **Structure-note creation & maintenance (kasten-only — no brain).** Detect persistent
  link-dense / shared-concept clusters from the kasten graph (the structural successor to the
  `≥2 shared tags` near-duplicate signal — see below and [structure-notes.md](structure-notes.md)).
  For a qualifying cluster: create the structure note with a `prompted-by:` citing the
  **recomputable graph signal**; drain each MOC's `## Candidates (unreviewed)` section (promote to
  a curated member with a role line, applying the dilution guard, or drop); re-check existing
  members still belong (prune stretch members); refresh `prompted-by:` if the cluster moved.
  Gardening is the *only* writer of curated MOC content.

- **Orphan audit.** Zettels with no links in either direction → find homes or flag. Orphan rate
  is a tracked health signal (design doc §7).
- **Near-duplicate audit.** Review the validity script's tag-overlap near-duplicate candidates
  (and sample beyond them). This is the embedding-index trigger signal (Decision #7/#10): if
  grep-based dedup is shown to be missing semantic near-duplicates, build the index.
- **Merge execution.** For confirmed duplicates: merge bodies, keep the better title, grep and
  rewrite all inbound links to the survivor, delete the loser. The one sanctioned
  note-deletion path.
- **Link audit.** Sample links; each justification must still pass the [links.md](links.md) §4
  quality bar. Verify bidirectional integrity: every link materialized at both ends with the
  correct inverse relation (validity rule 4).
- **`parallels` rate check.** Compute the kasten-wide `parallels` base rate; a rising rate
  flags lazy linking.
- **`kind:` distribution check.** A distribution overwhelmingly `distilled` flags a shallow
  kasten ([zettels.md](zettels.md) §2) — too few synthesis/inference/reframing zettels.
- **Vocabulary hygiene.** See [concepts.md](concepts.md): merge synonyms (re-tag), prune
  one-use/over-broad concepts, flag drifted definitions, and run the **backfill sweep** on any
  vocabulary change so it reaches retroactively across existing zettels (Decision #16).

Brain hygiene is **not** a gardening duty — it lives in the consolidation pass ([brain.md](brain.md)).
Note: there is no contradiction-backlink materialization duty — `contradicts` is an ordinary
symmetric bidirectional link, materialized at both ends when created (Decision #5R).
