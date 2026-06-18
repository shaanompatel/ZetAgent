# ROADMAP — Zettelkasten Knowledge Agent

> Persistent state across Claude Code sessions. Read at session start; update at session end and after each completed task. Design doc: `docs/zettelkasten-knowledge-agent-design.md` (authoritative).

## Approach (Decision #13)

**Spec-first, plugin-at-the-end.** We write and stress-test the *full* spec — ingestion → upkeep (consolidation, gardening) → usage (task-time traversal) — as plain markdown that an agent follows, and **distill it into a Claude Code plugin only at the very end** (M7). The hard part is the *method* (what makes a good read, a good zettel, a good link), not the packaging; proving the method as inspectable, debuggable docs before committing to plugin machinery keeps every weakness visible. (This is where plugin-conversion lives — the final milestone, not woven through earlier ones.)

**Validation by subagent role-play.** Each milestone refines a slice of the spec and tests it by handing the spec, cold, to fresh Sonnet subagents and watching them work — observing **both the end product (notes, links, graph) and the reading / note-taking behavior** — then revising the spec from what we see. A deterministic integrity script (built in M2) measures graph validity and health signals; quality is judged by inspection (no evaluation harness — Decision #12).

## Status

**Current milestone:** 2 — Ingestion deepening (reading strategy + single-doc stress test + validity script)
**Last session:** 2026-06-18 — Ran the first full cold Sonnet ingest of the attention paper (`docs/m2-stress/attention/`): strong zettels (10, 5 non-distilled) but the link graph had 4 dup-relation + 6 inverse-mismatch bugs, and the literature notes were judged too transcriptional. Big spec revision → **v0.8** (Decision #14): literature notes reframed as engaged reading (source notes + marked reader thoughts); pass-2 source revisits allowed; all hardcoded zettel counts removed; bidirectional linking hardened. design doc §5.1 + CLAUDE.md invariant amended to match. **Also learned:** subagent transcripts are NOT recoverable from the logs in this env — reading behavior must be watched live or driven in the main session. **Next:** re-run a full cold ingest against v0.8 (ideally a fresh/large doc to actually exercise metabolize-before-advance), and build the M2 validity/measurement script (with this run's bug-set as a fixture).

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

### M2 — Ingestion deepening: reading strategy + single-doc stress test ⬜
The ingestion *procedure* was proven on one document (the attention paper) at M1 — a fresh subagent given the spec produced good literature notes, zettels, and a diversely-typed link graph (`docs/m1-roleplay/`). M2 makes the procedure **concrete and robust**, with the **reading strategy** as the main gap, and stress-tests it across diverse documents. Still the **single-document case**: each run ingests one document into its own fresh/empty kasten; the shared, growing kasten is M3.

- ✅ **Concretize the reading strategy** (spec v0.7, 2026-06-16). Promoted out of `spec/ingestion.md §1` into its own `spec/reading.md`. Frame: **reading is navigation, not a scan** — linear by default, with non-linear moves (reconcile back / verify forward / re-read) as a *natural part of understanding*, explicitly **not** an encouragement to read out of order for its own sake. Load-bearing discipline = **metabolize-before-advance** (write a region's literature notes before fetching the next — the forcing function against rapid successive fetches with thin reasoning between). Per user: no scratchpad/trace artifact — the reflection-between-fetches is **observed via the run transcript** (tool-call sequence, timing, inter-call reasoning), which the harness already captures. Closing discipline stays light (recall sweep; load-bearing coverage is the downstream zettel-time check in `ingestion.md §2`, not a reading ledger). Oversized docs (`nemotron.pdf`) need no special windowing — same method, region-by-region becomes necessary not optional (`reading.md §6`). `ingestion.md §1` reduced to a pointer; `literature-notes.md` cross-ref repointed.
- ⬜ **Validity / measurement script** (deterministic, **NO LLM-as-judge** — Decision #12), run after each test ingest:
  - *Validity* (spec rules 1–7, 9): every zettel has ≥1 Sources block-ref; every `concepts:` tag exists in `concepts.md`; every link line has a valid relation + non-empty justification; every link materialized at both ends with the correct inverse; no quotes outside literature notes; every literature-note line has a page anchor + block ID; every structure note has `prompted-by:`; `brain/core.md` ≤100 lines (once brain exists).
  - *Graph integrity*: no broken `[[wikilinks]]`; every literature block-ref (`#^id`) resolves; orphan report.
  - *Measures / health signals*: relation distribution (flag if `extends`/`extended-by` >~50%), `kind` distribution (flag if distilled-dominant), `parallels` rate, tag-overlap near-duplicate candidates, basic counts.
- ⬜ **Single-document stress test across the corpus — iterative.** Observe **both the behavior and the output**, not just the artifacts.
  1. Run **one** fresh Sonnet subagent on a not-yet-used corpus document (e.g. a Mamba paper), ingesting per the revised spec into its own run dir under `docs/m2-stress/`.
  2. Observe: the *reading/note-taking behavior* (does it actually pause, reflect, question, jump? how does it decide what becomes a zettel?) and the *end product* (notes, zettels, links) + the validity script's report.
  3. Revise the spec from what we see.
  4. Then run the **remaining** corpus documents through fresh subagents (each single-doc, independent), refining until ingestion is stable.
- **Exit criteria:** a concrete, robust ingestion spec — especially the reading strategy — that holds up across several independent single-document ingests of diverse corpus documents; validity script working and run on each; user satisfied with **both** the subagents' reading behavior and their output.

### M3 — Multi-document ingestion ⬜ (hardest; the bulk of the testing budget)
Begins once M2's ingestion spec is concrete and the single-doc stress tests satisfy. The shared, **growing** kasten is a different class of problem and introduces its own issues to spec and stress-test:
- ⬜ Search-before-create under a **growing** kasten (never exercised in M1/M2 — every run there started from an empty kasten)
- ⬜ Dedup strategy (Decision #10) stress-tested against the hard case: semantically-same / lexically-different claims across documents
- ⬜ Cross-document linking quality, assessed **by inspection** (no baseline/compounding-curve comparison — Decision #12). Optional no-code check if ever wanted: hand-answer a few synthesis questions from the kasten vs. raw docs.
- ⬜ Embedding-index trigger watch (Decision #7/#10): if the validity script's near-duplicate candidates show grep-based dedup is missing semantic duplicates, revisit the deferred embedding index
- **Exit criteria:** 10+ documents ingested into one shared kasten; validity script clean; dup rate (script candidates + spot human review) and cross-doc link quality judged acceptable by user on inspection

### M4 — Primary brain + consolidation ⬜ (upkeep; spec + stress-test; Option A — strict, see design doc §4.2)
- ⬜ Tier structure (core/topics/log) + size caps
- ⬜ Consolidation pass with explicit merge/supersede/delete and promotion rule
- ⬜ Test: run consolidation every ~10 documents; inspect that the brain got better, not just bigger
- **Exit criteria:** brain stays within caps over a 20-document run; no world-claims accumulating in brain

### M5 — Task-time usage ⬜ (usage; spec + stress-test)
- ⬜ Traversal strategies for answering queries from the kasten
- ⬜ Mid-task kasten updates (new zettels from eureka moments during work)
- **Exit criteria:** synthesis questions answered via traversal with citations to zettels→literature→source spans

### M6 — Gardening ⬜ (upkeep; spec + stress-test)
- ⬜ Orphan detection, near-duplicate merge, link audit (kasten)
- ⬜ Tier-2 brain file merge/hygiene
- **Exit criteria:** gardening pass measurably improves the integrity script's health signals (orphan rate, relation diversity, near-duplicate candidate count) on an aged kasten

### M7 — Distill into the plugin ⬜ (only after the full spec is stable)
With ingestion → upkeep → usage all specified and stress-tested, package the method as a Claude Code plugin. The heavy logic stays in the spec; the plugin components point at it.
- ⬜ `plugin.json` manifest
- ⬜ Commands / skills for each capability (ingest, consolidate, garden, query/traverse), referencing the spec
- ⬜ Any agents/hooks needed; bundle the validity script
- ⬜ Install + usage docs
- **Exit criteria:** an installable plugin that reproduces the spec-driven workflow end to end. (Tooling: the `plugin-dev` and `skill-creator` skills.)

### Deferred (do not build now)
- Option B gist layer — design doc §8.1; revisit after M3 results
- Embedding index over kasten — design doc §8.2; trigger: grep-based dedup misses semantic near-duplicates

## Decisions log

| # | Decision | Where recorded | Date |
|---|---|---|---|
| 1 | Option A (strict brain/kasten separation) for initial build; B deferred | design doc §4.2, §8.1 | 2026-06-12 |
| 2 | Markdown-only, file-based memory; no external memory service | design doc §4.3, §8.1 | 2026-06-12 |
| 3 | Ahrens taxonomy + typed justified links; no Folgezettel IDs | design doc §5 | 2026-06-12 |
| 4 | ~~Eval harness built at M2, not at the end~~ — **superseded by #12** | design doc §7 | 2026-06-12 |
| 5 | ~~One-way links at newer note; backlinks mandatory in traversal; `contradicts` backlinks materialized by gardening~~ — **superseded by #5R** | design doc §5.2 | 2026-06-12 |
| 5R | Links are **bidirectional**, materialized at both notes, each end independently justified; no separate contradiction-backlink mechanism (contradicts is a symmetric link). Revises #5 per user review. | design doc §5.2, spec/links.md | 2026-06-12 |
| 11 | **Two-axis link model** (replaces the 5-relation set, which proved an `extends` monoculture): anchoring axis = subsumption triad (derivative/correlative/superordinate); logical axis = the relation label (`exemplifies`/`generalizes`, `extends`, `supports`, `qualifies`, `contradicts`, `contextualizes`, `parallels`, `prerequisite`). Relation-diversity, hierarchy-present, and tension-present added as health signals. Per user review. | design doc §5.2, spec/links.md §1–2, §5 | 2026-06-15 |
| 6 | Task-time eureka capture via brain inbox → consolidation promotion (no direct kasten writes under task pressure) | design doc §5.4 | 2026-06-12 |
| 7 | Controlled `concepts:` vocabulary in canonical `concepts.md`; pre-committed embedding-index trigger (dup-rate threshold) | design doc §5.2, §6.4 | 2026-06-12 |
| 8 | ~~Compounding curve is the headline eval metric; agentic-RAG matched-budget baseline added; cost-per-query reported~~ — **superseded by #12** | design doc §6.1, §7 | 2026-06-12 |
| 9 | Tier-1 cap: ~100 lines, eviction by demotion to tier 2 (oldest-untouched first) | design doc §4.3 | 2026-06-12 |
| 10 | Dedup strategy: layered grep (claim-as-filename + concepts.md alias index + fixed 4-step search-before-create + pre-committed embedding trigger); no embedding index or claim registry at start | spec §2.1, §4, §6.1 | 2026-06-12 |
| 14 | **Literature notes are engaged reading, not faithful-only transcription.** Pass 1 produces *source notes* (faithful, anchored — the provenance layer) **plus** the reader's own marked thoughts (`> comment:`/`> question:`/`> prediction:`/`> connection:` asides). Pass 2 may re-enter the source (not only the lit notes); provenance chain preserved (every zettel → lit-note block → span). **All hardcoded zettel counts dropped** (no "≥1 non-distilled/doc" target; coverage check → prompt, reversing the v0.4 forcing-function and v0.5/v0.6 mandate). Bidirectional linking hardened (inverse-not-same-label; only contradicts/parallels symmetric; one-relationship-per-pair; corrections touch both ends). **Amends source docs:** design doc §5.1 + CLAUDE.md two-pass invariant updated to match (user-approved). Per user direction after the first full cold ingest. | spec v0.8; spec/{literature-notes,zettels,ingestion,links,reading,layout}.md; design doc §5.1; CLAUDE.md | 2026-06-18 |
| 13 | **Spec-first, plugin-at-the-end + validate-by-subagent-role-play.** Develop and stress-test the full spec (ingestion → upkeep → usage) as inspectable markdown; distill into a Claude Code plugin only at the end (M7). Each milestone refines a spec slice and tests it by handing it cold to fresh Sonnet subagents, observing **both behavior and output**, and revising. Resolves the earlier open question of where plugin-conversion lives. Per user direction. | ROADMAP Approach, §M2, §M7 | 2026-06-16 |
| 12 | **Drop the evaluation harness entirely** — no compounding curve, no long-context/RAG/agentic-RAG baselines, no cost-per-query, no pre-registered synthesis-question scoring, and **no LLM-as-judge** (faithfulness / link-precision / self-containment scoring). Replace with a single **deterministic integrity/health script** (built in M2) run after test runs. **Trade-off accepted:** the project's central hypothesis (does the kasten beat RAG/long-context on synthesis?) will not be rigorously tested; note/link quality is judged by user inspection instead. Supersedes #4 and #8. **Conflicts with source docs that still carry the old plan and need amending if we want them consistent:** CLAUDE.md non-negotiable invariant ("eval harness built at M2"), design doc §6.1/§7, spec/layout.md (`eval/` description). Per user direction. | ROADMAP §M2; flagged: CLAUDE.md, design doc §6–7, spec/layout.md | 2026-06-15 |

## Open question raised this session (needs user awareness, not necessarily a decision)

- **Bidirectional links re-introduce edits to old notes** — the exact maintenance burden the
  original one-way design (Decision #5) existed to avoid. Decision #5R accepts it, bounded to
  append-only `## Links` edits (claim text never changes). If the maintenance cost or link
  churn proves painful at scale (M3), revisit whether the both-ends justification is worth it.

## Open questions for the user

- ~~Dedup/search-before-create mechanism at scale (§6.4)~~ — resolved by Decision #10
- ~~Test corpus placed in `corpus/` before M2~~ — resolved (5 papers added: attention, mamba ×2, gdn, nemotron)
- Quality targets for M2/M3 — with the harness dropped (Decision #12), there are no automated link-precision/dup-rate numbers; "acceptable" is now a **user judgment on inspection** plus the integrity script's health-signal flags. Worth deciding informally: roughly what orphan rate / `extends`-share / near-dup count should trip a "go garden it" reaction.
- ~~Should the source docs be amended to match Decision #12?~~ **Resolved (2026-06-16):** CLAUDE.md harness invariant removed (user); `spec/layout.md` `eval/` line + other spec harness refs scrubbed; design doc §6.1/§6.3/§7 carry "superseded by Decision #12" notes (original rationale retained as history). All source docs now consistent with Decisions #12/#13.

## Session log

(append entries here: date, what was done, what changed, next step)

- **2026-06-18 (M2 — first full cold ingest + spec v0.8)** — Ran two cold Sonnet subagent ingests of the attention paper into `docs/m2-stress/attention/`. **Run 1** (literature-notes only, A/B vs the m1 gold standard) produced higher recall (76 vs 53 notes) but confirmed the lit notes were essentially a bulleted rewrite of the source. **Run 2** (full pipeline) produced 53 lit notes, 10 zettels (5 non-distilled — reframing/synthesis×2/inference/tension, genuinely good), ~34 links with healthy relation diversity (`extends` only 1/34, monoculture stays dead). A deterministic cross-check (preview of the M2 validity script) found the zettel *content* strong but the **link graph buggy: 4 edges with two relations to one target + 6 inverse mismatches** — the bidirectionalization sweep is the most error-prone step, and agents can't self-audit it (62 tool calls, still wrong) → confirms the validity script is the linchpin. **Observability finding:** subagent inner turns are NOT persisted to the transcript JSONL in this env (no `isSidechain` entries) — my earlier "audit pacing via transcript" plan is wrong; behavior must be watched live or driven in the main session. **Spec v0.8 (Decision #14):** per user, literature notes reframed as engaged reading (faithful source notes + marked `> tag:` reader thoughts; coverage not transcription); pass 2 may re-enter the source; all hardcoded zettel counts removed (no min/max, coverage check softened to a prompt — reverses v0.4/v0.5/v0.6 forcing functions); zettels capture ideas *or questions* from author *or* reader. Bidirectional linking hardened (links.md §2–3 + ingestion.md §2 step 4 reconcile rules; validity rule 4 → one-relationship-per-pair; rule 6 split source/reader). Amended design doc §5.1 + CLAUDE.md invariant to match (user-approved). **Next:** fresh full cold ingest against v0.8 (prefer a not-yet-used and/or large doc to exercise metabolize-before-advance + §6); build the validity/measurement script using run-2's link bugs as the test fixture. **Open:** the m2 run-2 artifacts are kept as a pre-v0.8 fixture (buggy links intentionally preserved).

- **2026-06-16 (M2 step 1 — reading strategy)** — Wrote `docs/spec/reading.md` (spec → **v0.7**), promoting the reading process out of the thin `ingestion.md §1` sketch into a concrete, method-level file. Design settled via brainstorming: (1) reading is **navigation, not a scan** — linear-default, with reconcile-back / verify-forward / re-read as natural moves, *not* forced non-linearity; (2) the forcing function against fast successive low-reasoning fetches is **metabolize-before-advance** (a region's literature notes must exist before fetching more); (3) **observability via the run transcript**, not a scratchpad artifact (user preference) — we audit tool-call pacing + inter-call reasoning post-run; (4) closing discipline kept light (recall sweep + downstream coverage check, no reading ledger); (5) large docs handled by the same method (`§6`), no windowing procedure. Updated `ingestion.md §1` → pointer, `spec.md` index + version history, `literature-notes.md` cross-ref. **Next:** M2 step 2 — build the deterministic validity/measurement script (validity rules 1–7,9 + graph integrity + health signals); then step 3 — first fresh-Sonnet single-doc stress ingest into `docs/m2-stress/`, observing behavior (via transcript) and output.

- **2026-06-16 (ROADMAP restructure)** — Reframed the roadmap around an explicit **spec-first / plugin-at-the-end** philosophy (Decision #13): the full spec (ingestion → upkeep → usage) is developed and stress-tested via subagent role-play, and the plugin is a final distillation milestone (**M7**, newly added) — this is where plugin-conversion lives. **M2 rewritten** from "single-doc ingestion + integrity script" to **"ingestion deepening"**: (1) concretize the reading strategy (promote to `spec/reading.md`; agent reads at its own pace — pause, reflect, question, jump back/forward; non-linear chunking; active reflection over coverage mechanics), (2) build the deterministic validity/measurement script, (3) iterative single-doc stress test across the corpus — one fresh Sonnet subagent per not-yet-used document, observing **behavior and output**, revise spec, then run the rest. M3 reframed as the multi-doc (shared growing kasten) problem set. M4–M6 labeled as upkeep/usage spec+test milestones. **Next:** M2 step 1 — rewrite the reading strategy into a concrete `spec/reading.md`.

- **2026-06-15 (scope change)** — User decided to **drop the evaluation harness entirely** (Decision #12): no compounding curve, no RAG/long-context/agentic-RAG baselines, no cost-per-query, no LLM-as-judge. Replaced by a deterministic **integrity/health script** (M2) run after test runs — validity-rule checks + graph integrity + reported health signals. Flagged the consequence (no rigorous central-hypothesis test; quality judged by inspection) and the no-code fallback if a hypothesis answer is ever wanted. Updated M2 (retitled, harness bullet → integrity-script bullet, exit criteria), M3 (central-test bullet → inspection), M6 (exit criteria), decisions (#4/#8 superseded, #12 added), status, open questions. **Source docs still carry the old harness plan (CLAUDE.md invariant, design doc §6–7, spec/layout.md `eval/`) — awaiting user call on whether to reconcile them.** **Next:** M2 — reading approach (esp. large docs) + ingestion as a repeatable invocation + the integrity script; first real ingest into `kasten/`.

- **2026-06-15 (M1 exit)** — User signed off spec **v0.6**; **M1 complete**. Repo cleanup: pruned the two superseded role-play sets and consolidated the canonical (v0.6 cold-run) artifacts into a single `docs/m1-roleplay/` (findings.md + kasten/ + brain/); removed empty top-level scaffold dirs `src/ eval/ brain/ kasten/` (documented in spec/layout.md; recreated when their milestone populates them). User refined the canonical `concepts.md` and literature notes by hand. **Next:** M2 — design/test the document-reading approach, build the ingestion pipeline (read → literature notes → zettels → typed-link pass) in `src/`, and stand up the evaluation harness in `eval/`. Place the real corpus run output in `kasten/`. Use `docs/m1-roleplay/` as the gold-standard reference for output quality.
- **2026-06-15** — Second user review of role-play artifacts → spec **v0.5**: two-axis link model replacing the `extends` monoculture (Decision #11; design doc §5.2 updated), self-containment split into dangling-references + scope-conditions, relevance bar + central-coverage check, stronger push on non-obvious zettel kinds. Per user request, validated by a fresh Sonnet cold-run (not by hand-patching old zettels): `docs/m1-roleplay-sonnet-2/`. Result confirmed the fixes cold — `extends` fell from 38/38 of links to 4/45, decoder machinery covered, claims scoped, 2 tension zettels. Cold-run surfaced minor gaps → spec **v0.6** (exemplifies/generalizes inverse-naming warning, forward-link-table-first sweep, relevance/coverage counter-example, session-log format). Findings round 4. **Next:** user sign-off on v0.6 + sonnet-2 artifacts → M1 exit; then M2.
- **2026-06-12 (session 2)** — User reviewed M1 role-play and gave six directions. Applied as spec v0.3: bidirectional links (Decision #5R, supersedes #5; design doc §5.2 updated), contradiction-materialization mechanism removed, zettel spec deepened (six kinds, richness bar, self-containment, `kind:` field), high-recall literature extraction, multi-pass reading process, spec split into `docs/spec.md` + `docs/spec/*.md` (9 files). Demonstrated on role-play artifacts: 8 → 12 zettels (added synthesis/inference/reframing kinds), all links made bidirectional, +3 concepts, +8 finer literature notes (recall sweep). Findings round 2 in `docs/m1-roleplay/findings.md`. Then, at user request, ran an independent **cold-run validation**: a Sonnet subagent ingested the same paper following only the spec (no sight of `docs/m1-roleplay/`), output in `docs/m1-roleplay-sonnet/`. Confirmed the spec steers richness cold (7/15 non-distilled, convergent reframings) and surfaced real bugs → spec **v0.4** (bidirectionalization sweep made explicit; dependency-order downgraded to convenience; concept-vocabulary bootstrapping rule; richness soft forcing-function; multi-kind `kind:`). Findings round 3 in `docs/m1-roleplay/findings.md`. **Next:** user re-review of spec v0.4 + both artifact sets → M1 exit; then M2.
- **2026-06-12** — Repo initialized (corpus/ gitignored by default per CLAUDE.md; user added 5-paper corpus: attention, mamba ×2, gdn, nemotron). Dedup strategy proposed and signed off (Decision #10). Spec v0.1 drafted (`docs/spec.md`). Role-play ingestion of attention-is-all-you-need.pdf completed by hand: 29 literature notes, 11 concepts, 8 zettels, 6 typed links; all artifacts in `docs/m1-roleplay/`, findings F1–F7 in `docs/m1-roleplay/findings.md`. Spec revised to v0.2 (dependency-ordered pass 2, no-forced-links rule, block-ID insertion semantics, concept admission bar). **Next:** user reviews spec v0.2 + role-play artifacts → M1 exit; then M2 (ingestion pipeline + eval harness). Note: stray `corpus/.claude/settings.local.json` came with the corpus copy; harmless, gitignored.
