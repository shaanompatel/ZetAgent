# Spec — Validity / health script

The deterministic checker run as the pre-commit gate after **every ingest and every gardening
pass** ([versioning.md](versioning.md); ROADMAP M2; Decision #12: **no LLM-as-judge**). It answers two questions mechanically — *is this kasten valid against the spec?*
and *what do its health signals say?* — and leaves everything subjective (self-containment, link
faithfulness, world-claim purity) to inspection.

Lives at `eval/validate.py`. Python 3, **standard library only** (no pip dependencies), so it
bundles cleanly into the plugin at M7.

## 1. Invocation & scope

```
python3 eval/validate.py <run-dir>
```

`<run-dir>` is a directory containing `kasten/` and optionally `brain/` (e.g.
`docs/m2-stress/attention-v0.8`, or the top-level repo once a real `kasten/` exists). Brain
checks run only when `brain/` is present (forward-compat for M5).

**Exit code is a gate:** non-zero if any *validity* or *graph-integrity* violation is found; zero
otherwise. Health signals never affect the exit code.

## 2. Parsing model

A single pass builds an in-memory model of the kasten, then checks run against that model. Parsing
is **tolerant** — a malformed line is reported as a finding, never a crash.

- **Frontmatter:** a minimal stdlib parser for the YAML subset the spec actually uses —
  `key: value`, inline lists `[a, b, c]`, quoted strings, and the multi-value `kind: [a, b]` form.
  No external YAML dependency.
- **Body sections:** locate `## Links` and `## Sources` by heading.
- **Link line:** `- <relation> [[target]] — <justification>` (em-dash or hyphen separator).
  Captures relation, target slug, justification text.
- **Source ref:** `[[<doc-slug>#^<block-id>]]`.
- **Literature note line:** source bullets carry `(p.<n>, §<s>)` anchors and trailing `^<id>`
  block IDs; reader notes are `> <tag>: … ^<id>` blockquote asides.

## 3. Validity checks (hard errors — fail the run)

Mapped 1:1 to the validity checklist in [layout.md](layout.md). Rule numbers are kept for
traceability; **rule 1 is intentionally absent here** — it moved to a health signal (§5, and the
amendment note below). Rule 8 (self-containment) stays inspection-only.

| Rule | Check |
|---|---|
| 2 | Every `concepts:` tag on a zettel is a canonical name in `kasten/concepts.md`. |
| 3 | Every link line (both ends) has a relation from the known set (§6) **and** a non-empty justification. |
| 4 | **Bidirectional graph integrity** (see §4). |
| 5 | No source quotes outside literature notes — *heuristic* (see below). |
| 6 | Each literature **source** note has a `(p.…)` anchor and a `^id` block ID; each **reader** note (`> tag:`) has a `^id` block ID (anchor optional). |
| 7 | Every structure note has a non-empty `prompted-by:` frontmatter field. |
| 9 | `brain/core.md` ≤ 100 lines (checked only if `brain/` exists). "No world-claims in brain" stays inspection-only. |

**Rule 5 is a documented heuristic.** Mechanically distinguishing a copied source quote from an
allowed agent aside (`> agent inference:` in a zettel, §5 of [zettels.md](zettels.md)) is
imperfect. The rule fires when a blockquote line (`> …`) appears in a **zettel, structure note, or
brain file** and does **not** match the recognized aside form `> <tag>: …`. False positives are
cleared by rewording the aside or moving the quote to the literature note; this is acceptable
because the alternative (no check) leaves the most damaging spec violation — quotes leaking into
zettels — entirely unguarded.

## 4. Graph integrity

The most error-prone part of ingestion (the bidirectionalization sweep) and therefore the script's
reason to exist — agents could not self-audit it (ROADMAP, 2026-06-18). Hard errors:

- **No broken wikilinks.** Every `[[target]]` in a `## Links` line, every structure-note list
  entry, and every `[[doc#^id]]` source ref resolves to an existing file.
- **Every block-ref resolves.** For `[[doc#^id]]`, the `doc` literature file exists **and**
  contains the `^id` block ID.
- **Bidirectional materialization (rule 4).** For every link `A —r→ B`:
  - `B` exists and carries a link line back to `A`;
  - that reverse line uses the **correct inverse** of `r` (§6); writing the *same* label at both
    ends of an asymmetric relation is a violation (the inverse-mismatch bug);
  - **one relationship per unordered pair:** a node must not carry two link lines to the same
    target, and the `{A,B}` pair must resolve to exactly one relationship (the dup-relation bug —
    e.g. a note carrying both `contextualizes [[X]]` and `contextualized-by [[X]]`).

These three are the bug classes the pre-v0.8 fixture (`docs/m2-stress/attention/`) is known to
contain (4 dup-relation + 6 inverse-mismatch) and the script must surface them.

## 5. Health signals (reported, never fail)

Thresholds from [links.md](links.md) §5. Each prints a one-line summary plus a flag when it trips.

- **Sourceless zettels** *(former rule 1)*. Count and list zettels with no `## Sources` block or
  an empty one. Not a failure — a task-time/eureka zettel legitimately has no corpus span
  (design doc §5.4). But during an ingestion run a corpus-derived zettel with no source is almost
  certainly a mistake, so it is surfaced for the human to judge in context. *(Sources that are
  **present but broken** remain a graph-integrity hard error, §4.)*
- **Relation distribution** + **monoculture alarm:** flag if `extends`/`extended-by` is more than
  ~half of all links.
- **Hierarchy present:** flag if `exemplifies`/`generalizes` count is ~0 (flat kasten).
- **Tension present:** flag if `qualifies`+`contradicts` links and `kind: tension|open-question`
  zettels are ~0 (suspiciously agreeable kasten).
- **`parallels` rate:** report the share; a rising rate signals lazy linking.
- **`kind` distribution** + **distilled-dominant flag** (shallow-kasten warning).
- **Concept-tag near-duplicate candidates:** pairs of zettels sharing ≥2 concept tags, listed as
  dedup candidates (the embedding-index trigger watch, design doc §6.4).
- **Link density:** mean and median links per zettel (counting each materialized line once per
  node, so a bidirectional edge contributes to both endpoints' counts). The headline
  compounding signal — a kasten whose value lives in connections (design doc §1) should see
  density hold or rise as it grows, not flatline. Reported alongside the min/max and the orphan
  count (density's zero tail).
- **Orphans:** zettels with zero links (in or out).
- **Counts:** zettels, literature notes, structure notes, links, concepts.

## 6. Relation set and inverse map

Known relations (rule 3 validity) and their inverses (rule 4):

| Forward | Inverse | Symmetric |
|---|---|---|
| `exemplifies` | `generalizes` | no (the pair *is* the two ends — no `-by` form) |
| `extends` | `extended-by` | no |
| `supports` | `supported-by` | no |
| `qualifies` | `qualified-by` | no |
| `contextualizes` | `contextualized-by` | no |
| `prerequisite` | `prerequisite-for` | no |
| `contradicts` | `contradicts` | yes |
| `parallels` | `parallels` | yes |

## 7. Output format & exit code

Three grouped sections to stdout, each rule/signal prefixed `[OK]` / `[FAIL]` / `[flag]`, with
specific `file:line` offenders listed under any failure:

```
=== Validity ===
[OK]   Rule 2 concepts vocabulary: all tags canonical
[FAIL] Rule 4 bidirectional links: 6 violations
   - zettels/attention-is-content-addressing.md: two link lines to [[removing-recurrence-...]] (contextualizes + contextualized-by)
   - ...
=== Graph integrity ===
[OK]   wikilinks resolve; block-refs resolve
=== Health signals ===
[flag] relation distribution: extends 1/34 (3%) ok; qualifies 5, supports 6, ...
[flag] sourceless zettels: 0
   ...
SUMMARY: 6 violations across 1 rule → FAIL (exit 1)
```

Exit `0` only when the Validity and Graph-integrity sections are clean.

## 8. Accompanying spec amendment (rule 1 → health signal)

Relaxing rule 1 from a hard requirement to a health signal **changes a stated invariant** and
therefore amends source docs (recorded as a Decision in ROADMAP, mirroring how Decision #14 was
handled):

- [layout.md](layout.md) validity checklist: rule 1 reworded — provenance is *expected* for
  corpus-derived zettels and surfaced when missing, but a zettel may legitimately have no source
  (task/eureka origin, design doc §5.4); a *present* Sources block must still resolve.
- design doc §5.1 / §6.2–6.3: the provenance chain remains the anti-hallucination mechanism for
  corpus-derived zettels; note that task-origin zettels are the sanctioned exception.
- `CLAUDE.md` two-pass invariant: "every zettel must trace to a literature-note block" → "every
  *corpus-derived* zettel must trace…"; task-time zettels (brain inbox → consolidation) excepted.

These edits ship in the same change-set as the script.

## 9. Testing

- **Synthetic fixtures** (`eval/tests/fixtures/`): a minimal **valid** mini-kasten plus one
  **violator** per rule (unknown concept tag; empty justification; inverse mismatch; dup relation;
  broken wikilink; dangling block-ref; quote in a zettel; lit note missing anchor/ID; structure
  note missing `prompted-by`; over-long `brain/core.md`). `eval/tests/test_validate.py` asserts
  each rule fires exactly when it should and stays silent otherwise.
- **Integration smoke tests:** run against `docs/m2-stress/attention/` (must surface the known
  dup-relation + inverse-mismatch bug classes) and `docs/m2-stress/attention-v0.8/` (records its
  real state).

## 10. M4 additions (gardening support) — to build

The gardener ([gardening.md](gardening.md)) leans on the deterministic script. These checks ship
with M4. They keep the *judgment* in gardening but give it reliable structural signals.

- **Candidate-section is link-free (hard error).** A `## Candidates (unreviewed)` section in a
  structure note must contain **no `[[wikilink]]`** — candidates are proposals, not edges
  ([structure-notes.md](structure-notes.md)). Correspondingly, §4's "every structure-note list
  entry resolves" applies **only to curated members** (lines above the Candidates heading), not to
  candidate lines.
- **Candidate slug resolves (health flag).** Each `- candidate: <slug> — …` first token should
  name an existing zettel file; flag those that don't (a typo or a since-renamed zettel). Not a
  hard error — candidates are transient. Also report **candidate count per MOC** so an undrained
  backlog is visible.
- **Misplaced/duplicated justification (B2) (hard error).** A link line whose justification
  contains a clause that is **verbatim or near-verbatim identical to a *different* link's
  justification elsewhere** in the kasten — the residue of a botched bidirectionalization sweep
  (M3 finding B2). The duplicate-clause signal is what makes this detectable despite legitimate
  mid-justification em-dashes.
- **Hub-topic candidate signal (replaces the `≥2 shared tags` near-duplicate signal — B4).**
  *Surface* candidate hub topics per [gardening.md](gardening.md) §5 for gardening to judge:
  concept-tag groupings of ~5+ zettels, the high-degree hub zettels and their neighborhoods, and
  the interlinking *within* a grouping as corroboration (link structure is reported, **not** a
  filter — sparse groupings are still surfaced). This also feeds **dedup** (shared concepts +
  structural adjacency ≫ tag overlap alone). The noisy raw `≥2 shared tags` pair count is dropped.
- **`prompted-by:` still holds (health flag).** For each structure note, recompute its cited
  grouping signal; flag a MOC whose cited topic has dispersed (its concept grouping no longer holds)
  so gardening can refresh or retire it — *without* treating sparse interlinking as failure. (Rule 7
  keeps the *presence* hard-check.)
