# Spec — Validity / health script

The deterministic checker run as the pre-commit gate after **every ingest and every gardening
pass** ([versioning.md](versioning.md)); It answers two questions mechanically — *is this kasten valid against the spec?*
and *what do its health signals say?* — and leaves everything subjective (self-containment, link
faithfulness) to inspection.

Lives at `eval/validate.py`. Python 3, **standard library only** (no pip dependencies).

## 1. Invocation & scope

```
python3 eval/validate.py <run-dir>
```

`<run-dir>` is a directory containing `kasten/` (e.g.
`docs/m2-stress/attention-v0.8`, or the top-level repo once a real `kasten/` exists).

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

Mapped 1:1 to the validity checklist in [layout.md](layout.md); rule numbers match. Rule 7
(self-containment) is inspection-only and has no check. Sources are deliberately **not** a
validity rule — sourceless zettels are reported as a health signal instead (§5).

| Rule | Check |
|---|---|
| 1 | Every `concepts:` tag on a zettel is a canonical name in `kasten/concepts.md`. |
| 2 | Every link line (both ends) has a relation from the known set (§6) **and** a non-empty justification. |
| 3 | **Bidirectional graph integrity** (see §4). |
| 4 | No source quotes outside literature notes — *heuristic* (see below). |
| 5 | Each literature **source** note has a `(p.…)` anchor and a `^id` block ID; each **reader** note (`> tag:`) has a `^id` block ID (anchor optional). |
| 6 | No `[[wikilinks]]` inside a structure note's `## Candidates` section — candidates are plain `- candidate: <slug> — …` bullets. |

**Rule 4 is a documented heuristic.** Mechanically distinguishing a copied source quote from an
allowed agent aside (`> agent inference:` in a zettel, §5 of [zettels.md](zettels.md)) is
imperfect. The rule fires when a blockquote line (`> …`) appears in a **zettel or structure note** 
and does **not** match the recognized aside form `> <tag>: …`. False positives are
cleared by rewording the aside or moving the quote to the literature note; this is acceptable
because the alternative (no check) leaves the most damaging spec violation — quotes leaking into
zettels — entirely unguarded.

## 4. Graph integrity

The most error-prone part of ingestion (the bidirectionalization sweep) and therefore the script's
reason to exist — agents could not self-audit it. Hard errors:

- **No broken wikilinks.** Every `[[target]]` in a `## Links` line, every structure-note list
  entry, and every `[[doc#^id]]` source ref resolves to an existing file.
- **Every block-ref resolves.** For `[[doc#^id]]`, the `doc` literature file exists **and**
  contains the `^id` block ID.
- **Bidirectional materialization (rule 3).** For every link `A —r→ B`:
  - `B` exists and carries a link line back to `A`;
  - that reverse line uses the **correct inverse** of `r` (§6); writing the *same* label at both
    ends of an asymmetric relation is a violation (the inverse-mismatch bug);
  - **one relationship per unordered pair:** a node must not carry two link lines to the same
    target, and the `{A,B}` pair must resolve to exactly one relationship (the dup-relation bug —
    e.g. a note carrying both `contextualizes [[X]]` and `contextualized-by [[X]]`).
- **No duplicated justification text across pairs.** The same justification appearing verbatim
  on links belonging to *different* unordered pairs is the residue of a botched
  bidirectionalization sweep — a justification copied onto a link it does not describe. Hard
  error (trivially short justifications are ignored; rule 2 already requires them to be
  non-empty and specific).

The first three are the bug classes the pre-v0.8 fixture (`docs/m2-stress/attention/`) is known
to contain (4 dup-relation + 6 inverse-mismatch) and the script must surface them.

## 5. Health signals (reported, never fail)

Thresholds from [links.md](links.md) §5. Each prints a one-line summary plus a flag when it trips.

- **Sourceless zettels.** Count and list zettels with no `## Sources` block or
  an empty one. Not a failure — a task-time/eureka zettel legitimately has no corpus span. But during an ingestion run a corpus-derived zettel with no source is almost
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
  dedup candidates (the embedding-index trigger watch).
- **Link density:** mean and median links per zettel (counting each materialized line once per
  node, so a bidirectional edge contributes to both endpoints' counts). The headline
  compounding signal — a kasten whose value lives in connections should see
  density hold or rise as it grows, not flatline. Reported alongside the min/max and the orphan
  count (density's zero tail).
- **Orphans:** zettels with zero links (in or out).
- **Counts:** zettels, literature notes, structure notes, links, concepts.

## 6. Relation set and inverse map

Known relations (rule 2 validity) and their inverses (rule 3):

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
[OK]   Rule 1 concepts vocabulary: all tags canonical
[FAIL] Rule 3 bidirectional links: 6 violations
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
