# CLAUDE.md — Zettelkasten Knowledge Agent

## What this project is

We are building a knowledge agent (as a Claude Code plugin) that constructs and maintains its own zettelkasten while ingesting documents and doing knowledge work. The design overview — rationale, architecture, spec, risks — lives in `docs/zettelkasten-knowledge-agent-design.md`. **That document is authoritative.** Read it before doing anything substantive. The more detailed design lives in docs/spec.md and the docs/spec directory. That is also our main working surface where were are writing a specification for the note taking system/process. It should read like a wiki/tutorial for a person/agent trying to execute this note taking style. 

Minor note: ROADMAP.md was a progress-tracking file that was used earlier on in development,
but we have since migrated away from that. Any references to brain are also talking about a 
deprecated feature. 


## Things to always keep in mind

The main work in this repo is writing up the full spec in doc/spec across many different documents. One
common failure mode is conflicing information. That is something you should avoid and definitely bring up
if you see. And if implementation reveals a conflict with the design, stop and surface it; do not silently diverge.

The overall goal here is to come up with the full note taking spec/process first, then distill that into a
plugin. We are currently still at the stage of refining the spec. When writing/editing the spec, keep in mind
that it should read like a wiki/tutorial on this process. There should be no references to internal design decisions we make that are not relevant and it should read clearly. 

## Current state and process
- Test as you go. Small behaviors (e.g., how the agent reads through a document) matter and get deliberate testing, not just the big pipeline.
- When a design decision is genuinely open, propose a recommendation with reasoning and ask — do not pick silently.

## Repository layout

```
docs/        design doc and spec documents
corpus/      source documents for ingestion (user-provided; read-only)
eval/        eval script
```

## Git checkpointing

This project spans many stateless sessions, so commits are the durable record of progress.

- **Commit at meaningful checkpoints**: after each completed task or sub-step (not just at milestone boundaries) — a working ingestion step, a spec section, a passing test, a harness component. Small, logical commits over large batched ones.
- **Commit messages**: short imperative summary line (e.g., `Add typed-link validation to ingestion pass`)
- **Before starting a new task**, check `git status`/`git diff` for uncommitted work from a previous session and either commit or flag it to the user — don't build on top of an uncommitted, half-done state silently.
- **No destructive git operations** (force-push, `reset --hard`, history rewrites, deleting branches) without explicit user confirmation — same bar as other irreversible actions.
- Branching is unnecessary for now; commit to the main branch unless the user asks otherwise.

## Style and scope

- Prefer simple, inspectable mechanisms over clever ones. Everything should be debuggable by reading files.
- The skill-creator and plugin-dev skills could be useful in development
