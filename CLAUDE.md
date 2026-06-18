# CLAUDE.md — Zettelkasten Knowledge Agent

## What this project is

We are building a knowledge agent (as a Claude Code plugin) that constructs and maintains its own zettelkasten while ingesting documents and doing knowledge work. The full design — rationale, architecture, spec, risks — lives in `docs/zettelkasten-knowledge-agent-design.md`. **That document is authoritative.** Read it before doing anything substantive. If implementation reveals a conflict with the design, stop and surface it; do not silently diverge.

## Current state and process

- Track all progress in `ROADMAP.md`. At the start of every session, read it. At the end of every session (and after completing any task), update it: what was done, what was decided, what's next, any open questions for the user.
- Work milestone by milestone (defined in design doc §7 and ROADMAP.md). Do not start milestone N+1 before milestone N's exit criteria are met.
- Test as you go. Small behaviors (e.g., how the agent reads through a document) matter and get deliberate testing, not just the big pipeline.
- When a design decision is genuinely open, propose a recommendation with reasoning and ask — do not pick silently. Log decided items in ROADMAP.md under Decisions.

## Non-negotiable invariants (from the design doc)

- **Option A memory architecture** for this build: the primary brain is agent-centric meta-knowledge only; the kasten is the sole home of world-knowledge; strict promotion rule. Option B (gist layer) is deferred — see design doc §8. Do not implement B features now.
- **Markdown-only, file-based everything.** No external memory services, no vector DB as a source of truth. Embeddings, if ever needed, are a disposable index over files.
- **Obsidian compatibility**: plain markdown, `[[wikilinks]]`, standard YAML frontmatter. The kasten must open cleanly as a vault.
- **Typed, justified links**: every link carries a relation (`extends`, `contradicts`, `instance-of`, `parallels`, `prerequisite`) and a one-sentence prose justification. No bare links between zettels.
- **Two-pass ingestion**: literature notes — engaged reading: faithful source-anchored capture *plus* clearly-marked reader thoughts (comments, questions, predictions, connections) — before zettels (distilled, quote-free). Pass 2 works from the literature notes but may re-enter the source. Every zettel must still trace to a literature-note block which traces to a document span (provenance unchanged). (Decision #14.)
- **Search-before-create**: before any new zettel or brain file, search existing ones and explicitly decide link / extend / merge vs. create.
- **Zettels are atomic claims**, never topic summaries. If a note is turning into a wiki page, it's wrong.
- **Structure notes (MOCs) are lazy**: created only when a cluster has been observed, never preemptively.

## Repository layout

```
docs/        design doc and spec documents
corpus/      source documents for ingestion (user-provided; read-only)
kasten/      the zettelkasten (zettels/, literature/, structure/)
brain/       primary brain (core.md, topics/, log/)
src/         plugin implementation
eval/        evaluation harness, question sets, baseline runners, results
ROADMAP.md   milestone tracker and decision log (keep current)
```

(Adjust layout during milestone 1 if the spec demands it; record the change in ROADMAP.md.)

## Git checkpointing

This project spans many stateless sessions, so commits are the durable record of progress alongside ROADMAP.md.

- **Commit at meaningful checkpoints**: after each completed task or sub-step (not just at milestone boundaries) — a working ingestion step, a spec section, a passing test, a harness component. Small, logical commits over large batched ones.
- **Always pair a commit with its ROADMAP.md update.** The commit that finishes a task should include the ROADMAP checkbox/log change in the same commit, so history and state never drift apart.
- **Commit messages**: short imperative summary line (e.g., `Add typed-link validation to ingestion pass`), referencing the milestone/section when useful (`M2: ...`). No need for elaborate templates.
- **Before starting a new task**, check `git status`/`git diff` for uncommitted work from a previous session and either commit or flag it to the user — don't build on top of an uncommitted, half-done state silently.
- **Corpus handling**: confirm with the user whether `corpus/` source documents should be committed, gitignored, or kept out of the repo entirely (size/copyright). Default to gitignoring `corpus/` unless told otherwise.
- **No destructive git operations** (force-push, `reset --hard`, history rewrites, deleting branches) without explicit user confirmation — same bar as other irreversible actions.
- Branching is unnecessary for now; commit to the main branch unless the user asks otherwise.

## Memory boundary (Claude Code auto memory vs. this repo)

Auto memory is for environment and tooling trivia only: build/test commands, dependency quirks, debugging fixes, the user's workflow preferences. **All project state — milestone progress, design decisions, open questions, spec changes — goes in ROADMAP.md or the docs, never in auto memory.** If you find yourself writing a decision or a finding about the system's design into memory, that's the signal it belongs in ROADMAP.md; put it there and keep at most a pointer. (This is the same promotion rule the system we're building uses between its primary brain and its zettelkasten — apply it to yourself.)

## Style and scope

- Token efficiency is not a primary concern; correctness and quality of notes/links are.
- Prefer simple, inspectable mechanisms over clever ones. Everything should be debuggable by reading files.
- When writing zettels or brain entries during testing, write in your own words; never copy quotes from sources into zettels (quotes belong only in literature notes, clearly marked, and sparingly).
- The skill-creator and plugin-dev skills could be useful in development
