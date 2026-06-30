# M3-stress-v2 — worked run of the M4 gardening system

A second multi-document growing-kasten run (successor to `docs/m3-stress/`), this time
**exercising the full M4 system**: git-versioned kasten + validator-gated ingest commits +
periodic gardening with the validity-script §10 hub-topic signal.

## Design

- **6 documents**, ingested sequentially into one shared kasten by fresh Sonnet subagents:
  1. `attention-is-all-you-need` 2. `mambda` (Mamba) 3. `gdn` 4. `mamba-study`
  5. `nemotron` 6. `jamba` (new — a hybrid Transformer-Mamba-MoE model)
- **Gardening every 2 ingests → 3 gardens** (after docs 2, 4, 6), each a fresh Sonnet subagent.
- **Versioning** (Decision #19, test approximation): the run dir is committed to the project
  repo — one `ingest: …` commit per ingest (validator-gated), one `garden: …` commit per garden,
  tagged `m3v2-garden-<n>`. Gardens scope themselves by diffing since the last garden tag.

## Sequence

| Step | Actor | Commit |
|---|---|---|
| ingest #1 attention | fresh Sonnet | `ingest: attention` |
| ingest #2 mamba | fresh Sonnet | `ingest: mamba` |
| **garden 1** | fresh Sonnet | `garden: …` (tag `m3v2-garden-1`) |
| ingest #3 gdn | fresh Sonnet | `ingest: gdn` |
| ingest #4 mamba-study | fresh Sonnet | `ingest: mamba-study` |
| **garden 2** | fresh Sonnet | `garden: …` (tag `m3v2-garden-2`) |
| ingest #5 nemotron | fresh Sonnet | `ingest: nemotron` |
| ingest #6 jamba | fresh Sonnet | `ingest: jamba` |
| **garden 3** | fresh Sonnet | `garden: …` (tag `m3v2-garden-3`) |

Findings are written to `findings.md` at the end.
