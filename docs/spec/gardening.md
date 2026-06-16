# Spec — Gardening

Scheduled maintenance pass (procedure built in M6; spec'd here for completeness). Gardening is
the **one sanctioned editor of existing zettels** beyond append-only link additions
([zettels.md](zettels.md) §8).

Duties:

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
- **Vocabulary hygiene.** See [concepts.md](concepts.md): merge synonyms (re-tag), prune unused
  concepts, flag drifted definitions.
- **Brain hygiene (M4+).** Tier-1 cap enforcement by demotion; tier-2 merge; promotion-rule
  sweep (no world-claims in the brain).

Note: there is no contradiction-backlink materialization duty — `contradicts` is an ordinary
symmetric bidirectional link, materialized at both ends when created (Decision #5R).
