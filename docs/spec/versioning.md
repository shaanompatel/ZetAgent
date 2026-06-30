# Spec — Kasten versioning (git)

The kasten is a **git repository**, committed at every stage that changes it. Each ingestion is a
commit; each gardening pass is a commit. The git history is the kasten's audit trail — every
zettel, link, and concept-tag change is attributable to the ingest or garden that made it, and any
stage is diffable and revertible.

This is the substrate the gardener leans on (see [gardening.md](gardening.md)): gardening reads the
diff since the last garden to scope its work, instead of re-scanning the whole kasten every time.

## What is versioned

The whole kasten working tree — `kasten/zettels/`, `kasten/literature/`, `kasten/structure/`, and
`kasten/concepts.md`. A `brain/`, when present, shares the same repo (it is agent state too).
`corpus/` stays **gitignored** (read-only sources, possibly large/copyrighted — CLAUDE.md).

## Commit discipline

**One logical operation = one commit.** Never mix an ingest and a garden, or two ingests, in one
commit; the history must read as a clean sequence of stages.

- **Ingest commit.** After an ingestion finishes *and the validator passes* (the validator is the
  pre-commit gate — see [validity-script.md](validity-script.md)), commit the kasten. Message:

  ```
  ingest: <doc-slug> (+<z> zettels, +<c> concepts, +<l> link pairs)
  ```

  An ingest that does not pass the validator is **not** committed — it is repaired first, so every
  committed state is a valid one.

- **Garden commit.** After a gardening pass, commit. Message names the maintenance done, and the
  commit is **tagged** so the next garden can find it:

  ```
  garden: <n merges, p concept prunes, s structure notes; …>     [tag: garden-<n>]
  ```

  The garden commit message **is** the gardening log — there is no separate log file. The diff
  carries the detail; the message carries the summary.

## Diff-driven gardening

Because each ingest is its own commit and each garden is tagged, the gardener's first move is:

```
git diff garden-<last>..HEAD        # everything ingested since the last garden
```

That delta — the new/changed zettels, links, and concept tags — is gardening's primary work
surface, which keeps the pass sublinear in kasten size (the O(n) concern, M3 finding B3). Genuinely
global checks (orphans, relation distribution, cluster detection) still run over the whole graph,
but cheaply, off the validator's health signals rather than a fresh full read.

## Testing note (current spec-stress layout)

In stress tests the kasten lives inside a run directory in this project repo (e.g.
`docs/m3-stress/`), so we do **not** nest a second `.git`. The discipline is approximated with
ordinary project commits scoped to the run dir — one per ingest, one per garden, tagged the same
way — which is enough to exercise diff-driven gardening and stage-by-stage review. The deployed
system (and the M7 plugin) uses a dedicated git repo rooted at the vault.
