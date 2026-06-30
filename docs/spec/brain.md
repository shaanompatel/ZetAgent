# Spec — Primary brain

The primary brain is **agent-centric meta-knowledge only** (Option A, design doc §4.2): focus,
user observations, construction insights, cross-domain hunches, reasoning exhaust. The kasten is
the sole home of world-knowledge. **Strict promotion rule:** any brain item that is really a
claim about the world is promoted into a zettel; the brain keeps at most a pointer.

Built in M5; formats fixed here so earlier milestones log correctly. The **consolidation pass
(below) owns all brain upkeep** — tier-1 cap enforcement, tier-2 merge, the promotion sweep;
gardening ([gardening.md](gardening.md)) is kasten-only and never touches the brain (Decision #18).

## Tiers

- **`brain/core.md`** (tier 1) — always-in-context, CLAUDE.md-style. **Hard cap ~100 lines.**
  Sections: `## Current focus`, `## User`, `## Active threads`, `## Pointers` (into tier-2
  files and kasten structure notes). Eviction: during consolidation, oldest-untouched entries
  are demoted to tier-2 files (never silently deleted) until the cap holds.
- **`brain/topics/<slug>.md`** (tier 2) — agent-centric observations on one area: construction
  insights, cross-domain hunches, user-interest signals. **No world-claims** — if an entry
  asserts something about the world rather than about the kasten/user/work, consolidation
  promotes it to a zettel and leaves a pointer. **Not cluster detection** — topical clusters and
  structure notes are a deterministic kasten-graph concern owned by gardening
  ([gardening.md](gardening.md)); the brain neither finds clusters nor triggers MOCs.
- **`brain/log/<YYYY-MM-DD>-<n>.md`** (tier 3) — append-only per-session log; never edited after
  the session. Minimal format (consistency matters once sessions are automated):

  ```markdown
  ---
  type: brain-log
  session: 2026-06-15-1
  ---

  # Session log — 2026-06-15

  ## Ingested / answered
  - <document(s) ingested, or task answered>

  ## Search-before-create decisions (ingestion.md §3)
  - <candidate claim> — <link | extend | merge | create> — <one-line rationale>

  ## Rejected candidates
  - <candidate> — <why not a zettel>

  ## Observations / surprises
  - <agent-centric notes: coverage gaps left, distilled-only flag, construction surprises, cross-domain hunches, etc. — not cluster detection (that is gardening's, from the kasten graph)>
  ```
- **`brain/inbox.md`** — task-time eureka capture ([ingestion.md](ingestion.md) §4).

## Consolidation pass

Periodic (≈ every 10 documents in testing). Duties:

1. **Distill tier 3 → tiers 1–2.** Fold durable observations from session logs into topic
   files and core; logs stay as the append-only record.
2. **Enforce the tier-1 cap** by demotion (oldest-untouched first).
3. **Apply the promotion rule.** Sweep brain files for world-claims; promote each to a zettel
   (via full search-before-create) and replace it with a pointer. This is where brain/kasten
   redundancy is prevented.
4. **Drain the inbox.** Each item → zettel, tier-2 note, or discarded-with-logged-reason.

Consolidation is the calm moment where search-before-create discipline is applied to everything
captured cheaply under task pressure.
