# ROADMAP — Zettelkasten Knowledge Agent

> Persistent state across Claude Code sessions. Read at session start; update at session end and after each completed task. Design doc: `docs/zettelkasten-knowledge-agent-design.md` (authoritative).

## Status

**Current milestone:** 1 — Written spec
**Last session:** (none yet)

## Milestones

### M1 — Written spec ⬜
Produce `docs/spec.md`: file formats, frontmatter schemas (zettels, literature notes, structure notes, brain files), link-type definitions and justification format, folder layout, naming conventions, ingestion procedure, search-before-create procedure.
- ✅ Propose dedup/search strategy (design doc §6.4 — flagged "decide first"); user signed off 2026-06-12 (Decision #10)
- ✅ Spec the title-naming convention (spec §2.1)
- ✅ Spec the controlled `concepts:` vocabulary (spec §4)
- ✅ Spec link directionality (spec §5.2)
- ✅ Spec task-time capture: `brain/inbox.md` → consolidation drain duty (spec §6.3)
- ✅ Draft spec (`docs/spec.md` v0.1)
- ✅ Validate by manually role-playing ingestion of ONE corpus document end-to-end (no code); findings in `docs/m1-roleplay/findings.md` (artifacts: `docs/m1-roleplay/`)
- ✅ Revise spec from role-play findings (v0.2: F1–F4 → §6.2, §5.3, §3, §4)
- ⬜ User review of spec v0.2 ← **awaiting user**
- **Exit criteria:** user-approved spec; role-play produced plausible literature notes, zettels, and justified links

### M2 — Single-document ingestion + evaluation harness ⬜
Pipeline: read → literature notes → zettels → link pass. Built against the user-provided corpus.
- ⬜ Document-reading approach (chunking/pass strategy) designed and tested deliberately
- ⬜ Literature-note generation with source anchors
- ⬜ Zettel distillation + typed/justified link pass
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
| 5 | One-way links at newer note; backlinks mandatory in traversal; `contradicts` backlinks materialized by gardening | design doc §5.2 | 2026-06-12 |
| 6 | Task-time eureka capture via brain inbox → consolidation promotion (no direct kasten writes under task pressure) | design doc §5.4 | 2026-06-12 |
| 7 | Controlled `concepts:` vocabulary in canonical `concepts.md`; pre-committed embedding-index trigger (dup-rate threshold) | design doc §5.2, §6.4 | 2026-06-12 |
| 8 | Compounding curve is the headline eval metric; agentic-RAG matched-budget baseline added; cost-per-query reported | design doc §6.1, §7 | 2026-06-12 |
| 9 | Tier-1 cap: ~100 lines, eviction by demotion to tier 2 (oldest-untouched first) | design doc §4.3 | 2026-06-12 |
| 10 | Dedup strategy: layered grep (claim-as-filename + concepts.md alias index + fixed 4-step search-before-create + pre-committed embedding trigger); no embedding index or claim registry at start | spec §2.1, §4, §6.1 | 2026-06-12 |

## Open questions for the user

- Dedup/search-before-create mechanism at scale (§6.4) — agent to propose in M1
- Test corpus: needs to be placed in `corpus/` before M2 (10–20 documents the user knows well, with real cross-document connections)
- Quality targets for M2/M3 (link precision %, acceptable dup rate) — set together when harness exists

## Session log

(append entries here: date, what was done, what changed, next step)

- **2026-06-12** — Repo initialized (corpus/ gitignored by default per CLAUDE.md; user added 5-paper corpus: attention, mamba ×2, gdn, nemotron). Dedup strategy proposed and signed off (Decision #10). Spec v0.1 drafted (`docs/spec.md`). Role-play ingestion of attention-is-all-you-need.pdf completed by hand: 29 literature notes, 11 concepts, 8 zettels, 6 typed links; all artifacts in `docs/m1-roleplay/`, findings F1–F7 in `docs/m1-roleplay/findings.md`. Spec revised to v0.2 (dependency-ordered pass 2, no-forced-links rule, block-ID insertion semantics, concept admission bar). **Next:** user reviews spec v0.2 + role-play artifacts → M1 exit; then M2 (ingestion pipeline + eval harness). Note: stray `corpus/.claude/settings.local.json` came with the corpus copy; harmless, gitignored.
