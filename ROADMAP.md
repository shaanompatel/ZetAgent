# ROADMAP — Zettelkasten Knowledge Agent

> Persistent state across Claude Code sessions. Read at session start; update at session end and after each completed task. Design doc: `docs/zettelkasten-knowledge-agent-design.md` (authoritative).

## Status

**Current milestone:** 1 — Written spec
**Last session:** (none yet)

## Milestones

### M1 — Written spec ⬜
Produce `docs/spec.md`: file formats, frontmatter schemas (zettels, literature notes, structure notes, brain files), link-type definitions and justification format, folder layout, naming conventions, ingestion procedure, search-before-create procedure.
- ⬜ Propose dedup/search strategy (design doc §6.4 — flagged "decide first"); get user sign-off
- ⬜ Spec the title-naming convention (most load-bearing piece for grep-based dedup)
- ⬜ Spec the controlled `concepts:` vocabulary: canonical `concepts.md`, frontmatter field, vocabulary hygiene rules (design doc §5.2)
- ⬜ Spec link directionality: one-way at newer note; traversal-must-read-backlinks mandate; contradiction-backlink materialization in gardening (design doc §5.2)
- ⬜ Spec task-time capture: brain-side inbox → promotion via consolidation; add the duty to the consolidation spec (design doc §5.4)
- ⬜ Draft spec
- ⬜ Validate by manually role-playing ingestion of ONE corpus document end-to-end (no code); record findings
- ⬜ Revise spec from role-play findings; user review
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

## Open questions for the user

- Dedup/search-before-create mechanism at scale (§6.4) — agent to propose in M1
- Test corpus: needs to be placed in `corpus/` before M2 (10–20 documents the user knows well, with real cross-document connections)
- Quality targets for M2/M3 (link precision %, acceptable dup rate) — set together when harness exists

## Session log

(append entries here: date, what was done, what changed, next step)
