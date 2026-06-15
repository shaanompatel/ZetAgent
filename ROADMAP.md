# ROADMAP — Zettelkasten Knowledge Agent

> Persistent state across Claude Code sessions. Read at session start; update at session end and after each completed task. Design doc: `docs/zettelkasten-knowledge-agent-design.md` (authoritative).

## Status

**Current milestone:** 2 — Single-document ingestion + evaluation harness (M1 complete)
**Last session:** 2026-06-15 — M1 signed off (spec v0.6). Repo cleaned: role-play consolidated to one canonical set under `docs/m1-roleplay/`; empty scaffold dirs (`src/ eval/ brain/ kasten/`) removed, to be recreated when their milestone populates them.

## Milestones

### M1 — Written spec ✅ (signed off 2026-06-15, spec v0.6)
Produce `docs/spec.md`: file formats, frontmatter schemas (zettels, literature notes, structure notes, brain files), link-type definitions and justification format, folder layout, naming conventions, ingestion procedure, search-before-create procedure.
- ✅ Propose dedup/search strategy (design doc §6.4 — flagged "decide first"); user signed off 2026-06-12 (Decision #10)
- ✅ Spec the title-naming convention (spec §2.1)
- ✅ Spec the controlled `concepts:` vocabulary (spec §4)
- ✅ Spec link directionality (spec §5.2)
- ✅ Spec task-time capture: `brain/inbox.md` → consolidation drain duty (spec §6.3)
- ✅ Draft spec (now `docs/spec.md` index + `docs/spec/*.md`, v0.3 after two review rounds)
- ✅ Validate by manually role-playing ingestion of ONE corpus document end-to-end (no code); findings in `docs/m1-roleplay/findings.md` (artifacts: `docs/m1-roleplay/`)
- ✅ Revise spec from role-play findings (v0.2: F1–F4)
- ✅ Revise spec from user review round 2 (v0.3: bidirectional links, dropped contradiction mechanism, six zettel kinds + richness bar + self-containment, high-recall lit notes, multi-pass reading, spec split into files) — see `docs/m1-roleplay/findings.md` round 2
- ✅ Independent cold-run validation: Sonnet subagent ingested the same paper from the spec alone (artifacts `docs/m1-roleplay-sonnet/`). Confirmed spec steers richness cold (7/15 non-distilled). Fixed the bugs it surfaced → spec v0.4 (bidirectionalization sweep, concept bootstrapping, richness forcing-function, multi-kind). See `docs/m1-roleplay/findings.md` round 3
- ✅ Second user review (4 directions: self-containment failure modes, link `extends` monoculture, push non-obvious notes, central-machinery coverage) → spec v0.5; design doc §5.2 + Decision #11 updated
- ✅ Second cold-run validation against v0.5: confirmed monoculture fixed (`extends` 4/45 vs 38/38 before), decoder covered, scopes stated, 2 tension zettels. Fixed gaps it surfaced → spec v0.6. See `docs/m1-roleplay/findings.md` round 4
- ✅ User sign-off on spec v0.6 (2026-06-15)
- ✅ Repo cleanup: consolidated 3 role-play sets → 1 canonical (`docs/m1-roleplay/`, the v0.6 cold-run output); removed empty scaffold dirs
- **Exit criteria:** ✅ user-approved spec (v0.6); role-play produced plausible, well-scoped literature notes, zettels, and a diversely-typed justified link network. Canonical worked example kept at `docs/m1-roleplay/` as the M1 reference / M2 gold standard.

### M2 — Single-document ingestion + evaluation harness ⬜
Pipeline: read → literature notes → zettels → link pass. Built against the user-provided corpus.
- ⬜ Document-reading approach (chunking/pass strategy) designed and tested deliberately
- ⬜ Literature-note generation with source anchors
- ⬜ Zettel distillation + typed/justified link pass
- ⬜ Note for anchor-to-span verifier: block IDs are creation-ordered, so they are non-monotonic vs document order (spec literature-notes.md §3) — the verifier must not assume numeric order matches span order
- ⬜ Evaluation harness: compounding-curve protocol (fixed question set re-run every N documents, kasten vs. RAG slopes), ingestion-quality-over-time tracking, link-precision sampling protocol, near-duplicate rate measurement (with embedding-index trigger threshold), anchor-to-span verification of literature notes, health signals (`parallels` base rate, orphan rate, tier-1 size), synthesis question sets written pre-ingestion, long-context baseline runner, RAG baseline runner, agentic-RAG matched-budget baseline runner, cost-per-query reporting
- **Exit criteria:** one document ingests cleanly; user judges note/link quality acceptable on inspection; harness runs end to end

### M3 — Multi-document ingestion ⬜ (hardest; bulk of testing budget)
- ⬜ Search-before-create under growing kasten
- ⬜ Dedup strategy from M1 implemented and stress-tested
- ⬜ Cross-document linking quality measured
- ⬜ Run evaluation harness vs. baselines on synthesis questions ← **central hypothesis test (design doc §6.1)**
- **Exit criteria:** 10+ documents ingested; dup rate and link precision within targets set in M2; baseline comparison results recorded here

### M4 — Primary brain + consolidation ⬜ (Option A — strict, see design doc §4.2)
- ⬜ Tier structure (core/topics/log) + size caps
- ⬜ Consolidation pass with explicit merge/supersede/delete and promotion rule
- ⬜ Test: run consolidation every ~10 documents; inspect that the brain got better, not just bigger
- **Exit criteria:** brain stays within caps over a 20-document run; no world-claims accumulating in brain

### M5 — Task-time usage ⬜
- ⬜ Traversal strategies for answering queries from the kasten
- ⬜ Mid-task kasten updates (new zettels from eureka moments during work)
- **Exit criteria:** synthesis questions answered via traversal with citations to zettels→literature→source spans

### M6 — Gardening ⬜
- ⬜ Orphan detection, near-duplicate merge, link audit (kasten)
- ⬜ Tier-2 brain file merge/hygiene
- **Exit criteria:** gardening pass measurably improves harness metrics on an aged kasten

### Deferred (do not build now)
- Option B gist layer — design doc §8.1; revisit after M3 results
- Embedding index over kasten — design doc §8.2; trigger: grep-based dedup misses semantic near-duplicates

## Decisions log

| # | Decision | Where recorded | Date |
|---|---|---|---|
| 1 | Option A (strict brain/kasten separation) for initial build; B deferred | design doc §4.2, §8.1 | 2026-06-12 |
| 2 | Markdown-only, file-based memory; no external memory service | design doc §4.3, §8.1 | 2026-06-12 |
| 3 | Ahrens taxonomy + typed justified links; no Folgezettel IDs | design doc §5 | 2026-06-12 |
| 4 | Eval harness built at M2, not at the end | design doc §7 | 2026-06-12 |
| 5 | ~~One-way links at newer note; backlinks mandatory in traversal; `contradicts` backlinks materialized by gardening~~ — **superseded by #5R** | design doc §5.2 | 2026-06-12 |
| 5R | Links are **bidirectional**, materialized at both notes, each end independently justified; no separate contradiction-backlink mechanism (contradicts is a symmetric link). Revises #5 per user review. | design doc §5.2, spec/links.md | 2026-06-12 |
| 11 | **Two-axis link model** (replaces the 5-relation set, which proved an `extends` monoculture): anchoring axis = subsumption triad (derivative/correlative/superordinate); logical axis = the relation label (`exemplifies`/`generalizes`, `extends`, `supports`, `qualifies`, `contradicts`, `contextualizes`, `parallels`, `prerequisite`). Relation-diversity, hierarchy-present, and tension-present added as health signals. Per user review. | design doc §5.2, spec/links.md §1–2, §5 | 2026-06-15 |
| 6 | Task-time eureka capture via brain inbox → consolidation promotion (no direct kasten writes under task pressure) | design doc §5.4 | 2026-06-12 |
| 7 | Controlled `concepts:` vocabulary in canonical `concepts.md`; pre-committed embedding-index trigger (dup-rate threshold) | design doc §5.2, §6.4 | 2026-06-12 |
| 8 | Compounding curve is the headline eval metric; agentic-RAG matched-budget baseline added; cost-per-query reported | design doc §6.1, §7 | 2026-06-12 |
| 9 | Tier-1 cap: ~100 lines, eviction by demotion to tier 2 (oldest-untouched first) | design doc §4.3 | 2026-06-12 |
| 10 | Dedup strategy: layered grep (claim-as-filename + concepts.md alias index + fixed 4-step search-before-create + pre-committed embedding trigger); no embedding index or claim registry at start | spec §2.1, §4, §6.1 | 2026-06-12 |

## Open question raised this session (needs user awareness, not necessarily a decision)

- **Bidirectional links re-introduce edits to old notes** — the exact maintenance burden the
  original one-way design (Decision #5) existed to avoid. Decision #5R accepts it, bounded to
  append-only `## Links` edits (claim text never changes). If the maintenance cost or link
  churn proves painful at scale (M3), revisit whether the both-ends justification is worth it.

## Open questions for the user

- Dedup/search-before-create mechanism at scale (§6.4) — agent to propose in M1
- Test corpus: needs to be placed in `corpus/` before M2 (10–20 documents the user knows well, with real cross-document connections)
- Quality targets for M2/M3 (link precision %, acceptable dup rate) — set together when harness exists

## Session log

(append entries here: date, what was done, what changed, next step)

- **2026-06-15 (M1 exit)** — User signed off spec **v0.6**; **M1 complete**. Repo cleanup: pruned the two superseded role-play sets and consolidated the canonical (v0.6 cold-run) artifacts into a single `docs/m1-roleplay/` (findings.md + kasten/ + brain/); removed empty top-level scaffold dirs `src/ eval/ brain/ kasten/` (documented in spec/layout.md; recreated when their milestone populates them). User refined the canonical `concepts.md` and literature notes by hand. **Next:** M2 — design/test the document-reading approach, build the ingestion pipeline (read → literature notes → zettels → typed-link pass) in `src/`, and stand up the evaluation harness in `eval/`. Place the real corpus run output in `kasten/`. Use `docs/m1-roleplay/` as the gold-standard reference for output quality.
- **2026-06-15** — Second user review of role-play artifacts → spec **v0.5**: two-axis link model replacing the `extends` monoculture (Decision #11; design doc §5.2 updated), self-containment split into dangling-references + scope-conditions, relevance bar + central-coverage check, stronger push on non-obvious zettel kinds. Per user request, validated by a fresh Sonnet cold-run (not by hand-patching old zettels): `docs/m1-roleplay-sonnet-2/`. Result confirmed the fixes cold — `extends` fell from 38/38 of links to 4/45, decoder machinery covered, claims scoped, 2 tension zettels. Cold-run surfaced minor gaps → spec **v0.6** (exemplifies/generalizes inverse-naming warning, forward-link-table-first sweep, relevance/coverage counter-example, session-log format). Findings round 4. **Next:** user sign-off on v0.6 + sonnet-2 artifacts → M1 exit; then M2.
- **2026-06-12 (session 2)** — User reviewed M1 role-play and gave six directions. Applied as spec v0.3: bidirectional links (Decision #5R, supersedes #5; design doc §5.2 updated), contradiction-materialization mechanism removed, zettel spec deepened (six kinds, richness bar, self-containment, `kind:` field), high-recall literature extraction, multi-pass reading process, spec split into `docs/spec.md` + `docs/spec/*.md` (9 files). Demonstrated on role-play artifacts: 8 → 12 zettels (added synthesis/inference/reframing kinds), all links made bidirectional, +3 concepts, +8 finer literature notes (recall sweep). Findings round 2 in `docs/m1-roleplay/findings.md`. Then, at user request, ran an independent **cold-run validation**: a Sonnet subagent ingested the same paper following only the spec (no sight of `docs/m1-roleplay/`), output in `docs/m1-roleplay-sonnet/`. Confirmed the spec steers richness cold (7/15 non-distilled, convergent reframings) and surfaced real bugs → spec **v0.4** (bidirectionalization sweep made explicit; dependency-order downgraded to convenience; concept-vocabulary bootstrapping rule; richness soft forcing-function; multi-kind `kind:`). Findings round 3 in `docs/m1-roleplay/findings.md`. **Next:** user re-review of spec v0.4 + both artifact sets → M1 exit; then M2.
- **2026-06-12** — Repo initialized (corpus/ gitignored by default per CLAUDE.md; user added 5-paper corpus: attention, mamba ×2, gdn, nemotron). Dedup strategy proposed and signed off (Decision #10). Spec v0.1 drafted (`docs/spec.md`). Role-play ingestion of attention-is-all-you-need.pdf completed by hand: 29 literature notes, 11 concepts, 8 zettels, 6 typed links; all artifacts in `docs/m1-roleplay/`, findings F1–F7 in `docs/m1-roleplay/findings.md`. Spec revised to v0.2 (dependency-ordered pass 2, no-forced-links rule, block-ID insertion semantics, concept admission bar). **Next:** user reviews spec v0.2 + role-play artifacts → M1 exit; then M2 (ingestion pipeline + eval harness). Note: stray `corpus/.claude/settings.local.json` came with the corpus copy; harmless, gitignored.
