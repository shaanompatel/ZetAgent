# Spec — Zettelkasten Knowledge Agent (v0.15)

Operational specification: file formats, naming, procedures, disciplines. The design
doc (`zettelkasten-knowledge-agent-design.md`) is authoritative on *why*; this spec is
authoritative on *how*. A conflict between them is a bug — surface it, don't diverge silently.

The spec is split into focused files (this is the index). Read in order on first pass:

| File | Covers |
|---|---|
| [spec/layout.md](spec/layout.md) | Repository layout; the `type:` frontmatter discriminator; validity checklist |
| [spec/versioning.md](spec/versioning.md) | **The kasten is a git repo** — commit per ingest + per garden; diff-driven gardening |
| [spec/zettels.md](spec/zettels.md) | **What a zettel is and what goes in one** — kinds, richness bar, self-containment, atomicity, immutability, format |
| [spec/literature-notes.md](spec/literature-notes.md) | **Engaged reading notes** — faithful source notes + the reader's own marked thoughts (`> tag:` asides); coverage not transcription; anchors and block IDs |
| [spec/links.md](spec/links.md) | Typed, **bidirectional**, justified links; relations and their inverses; quality bar |
| [spec/concepts.md](spec/concepts.md) | The controlled concept vocabulary (`kasten/concepts.md`) and its hygiene |
| [spec/reading.md](spec/reading.md) | **How a document is read** — navigation not scan; orient → metabolize-before-advance → recall sweep; large docs |
| [spec/ingestion.md](spec/ingestion.md) | Two-pass ingestion: harvest → draft → link → bookkeeping → commit (reading lives in reading.md) |
| [spec/structure-notes.md](spec/structure-notes.md) | Lazy MOCs; gardening-owned; non-wikilink candidate proposals |
| [spec/gardening.md](spec/gardening.md) | **The upkeep pass** — validity/linking/concepts/structure-notes; diff-driven |
| [spec/brainstorming.md](spec/brainstorming.md) | **Using the kasten** — brainstorming for open-ended tasks; read-only; rounds of orient → enter → walk, then write; the brainstorm document and its three tests |

## Version history
- **v0.15** (2026-07-08) — Consistency pass after the v0.14 cleanup. Two rule changes:
  structure notes **no longer require `prompted-by:`**, and **sourceless zettels are valid**
  (surfaced as a health signal, not a validity gate — a task-time/eureka zettel legitimately has
  no corpus span). The `layout.md` validity checklist renumbered accordingly (1–6 mechanical +
  self-containment by inspection) and gains the candidates-link-free rule the validator already
  enforced; `validity-script.md` re-aligned with it and now documents the duplicated-justification
  (B2) graph-integrity check. `validate.py` brought up to date: prompted-by and brain checks
  removed, rule codes renumbered to match. Search-before-create reframed in the design doc as a
  redundancy/dedup discipline, not a headline mechanism. Plus many dangling-reference and
  typo fixes across the spec from the same pass.
- **v0.14** (2026-07-08) — Major manual cleanup of the spec and CLAUDE.md; ROADMAP.md removed entirely.
- **v0.13** (2026-07-02) — Removed all mentions of the agent brain.
- **v0.12** (2026-06-30) — **The M4 gardening spec proper** + the git-versioning substrate it rests
  on. (1) New `versioning.md`: the **kasten is a git repository**, committed once per ingest (after
  the validator passes — every committed state is valid) and once per gardening pass (tagged
  `garden-<n>`); the git history is the audit trail and the substrate for **diff-driven gardening**
  (read the diff since the last garden to scope the pass sublinearly — M3 finding B3). (2)
  `gardening.md` rewritten as the **M4 upkeep pass**: validator-as-backbone (continuous, per-ingest)
  vs gardening-as-judgment (periodic + on-demand; default ~every 10 docs / 50 new zettels);
  diff-driven scoping; ordered duties (validity → linking → dedup/merge → concept hygiene with the
  backfill sweep → structure notes → orphans → commit); and a **hub-topic candidate signal** —
  gardening *surfaces* structure-note candidates from concept-tag groupings (~5+ zettels) and
  high-degree hub zettels, with link structure as **corroboration not a gate** (a structure note is
  where un-linked co-membership is gathered) and *no* multi-ingest persistence requirement (a single
  rich document may warrant a hub) — then judges coherence. Replaces the noisy `≥2-shared-tags`
  near-dup signal (B4) and doubles as the dedup signal. Kasten-only.
  (3) `structure-notes.md`: `## Candidates` proposals are **deliberately not `[[wikilinks]]`** —
  `- candidate: <slug> — …` plain bullets, so a proposal never renders as a graph edge or counts as
  a link; only gardening converts a candidate to a curated member. (4) `validity-script.md §10`: the
  M4 checks to build (candidate-section link-free hard rule; candidate-slug + count health; B2
  misplaced-justification; structural cluster signal; `prompted-by:` still-holds). (5) `ingestion.md`
  gains a **commit step** and the non-wikilink candidate wording; `layout.md`/index updated. Per user
  direction.
- **v0.11** (2026-06-30) — **Structure-note creation/maintenance decoupled from the brain and moved
  to gardening**, after the M3 5-doc gauge (`docs/m3-stress/`, finding B6/§F) showed the only MOC
  produced had **faked provenance** — `prompted-by:` cited brain-log "cluster observations" the same
  ingesting agent had back-filled (the brain trigger is M5/unbuilt), and a later ingest mutated the
  note unreviewed. Reframe (no schema change): (1) `structure-notes.md` — MOCs are a **gardening
  artifact**, created only from a **deterministic kasten-graph cluster signal** (the structural
  successor to the `≥2 shared tags` near-dup signal), `prompted-by:` now cites that *recomputable*
  signal not a brain log; ownership is **not the brain** (cluster signal lives in the kasten graph;
  gardening supplies the laziness the brain was standing in for) and **not an ingesting agent's
  in-the-moment judgment**. (2) Ingestion's only MOC touch is **append-only proposals to a
  quarantined `## Candidates (unreviewed)` section** (the `inbox.md` pattern); gardening drains it,
  promoting with a role line under a **dilution guard** (true cluster member, not a metaphorical
  stretch — the run's `latentmoe`/`mtp` over-attraction) or dropping. (3) `gardening.md` — adds the
  structure-note duty and scopes gardening to the **kasten only (no brain)**; brain upkeep stays in
  the consolidation pass. Paired with the roadmap restructure: gardening is
  **pulled up to become the next milestone, M4** (old M6), splitting M3 around it; brain → M5,
  usage → M6. Evidence in `docs/m3-stress/findings.md §F`.
- **v0.10** (2026-06-30) — `concepts.md` admission bar reframed after the M3 5-doc growing-kasten
  gauge (`docs/m3-stress/`) surfaced both failure modes at once: a one-use rot concept
  (`encoder-decoder`), an over-broad non-discriminating tag (`sequence-modeling`, 24/37), and a
  scattered latent cluster with no handle (4 hybrid-architecture zettels). Root cause: the v0.9
  "resolve uncertainty toward *not* admitting" lazy bias traded a *detectable* over-creation risk
  for an *undetectable* under-coverage risk — and the "tag with the nearest broader concept"
  fallback is what inflated the broad tags into noise. Fix (wording + discipline, no schema change):
  (1) admission bar is now **judgment about whether the concept names a reusable kind**, not a
  forecast of a ≥2 count; (2) the ≥2 test is recast as the *retrospective* over-creation net
  (gardening prune), paired with a new **backfill sweep** — minting greps aliases across the
  existing kasten and retags prior matches, so a late mint captures the past and no future-use
  prediction is needed; (3) explicit **bias toward minting the distinction** when judgment is
  balanced (under-coverage is the costlier, harder-to-detect error); (4) new **over-broad-tag**
  gardening flag (a tag on most of the kasten is split or retired). Good judgment stays central —
  the nets make errors cheap, they do not license eager minting.
- **v0.9** (2026-06-18) — Three clarity fixes from the Mamba cold-ingest run
  (`docs/m2-stress/mamba/`), all wording-only (the run passed validity with 0 graph bugs; these
  pre-empt judgment calls the agent flagged). (1) `literature-notes.md §3`: reader-note anchoring
  given an *aboutness-not-proximity* test plus a borderline worked example (anchor when the thought
  is *about* one span; omit when a span merely triggered a thought that ranges beyond it; when
  unsure, prefer anchoring). (2) `ingestion.md §2 step 2`: the "forward-going" definition hoisted to
  the front of the step and stated plainly — an edge *this* note introduces, label following the
  relationship not the drafting direction, inverse labels at draft time are fine — so it is no
  longer a mid-paragraph parenthetical that gets missed. (3) `links.md §3`: added a *second* worked
  example for the `exemplifies`/`generalizes` pair in the **abstract→concrete** (sweep) direction —
  the one that misfires as `exemplified-by` — to complement the existing concrete→abstract example.
  Considered and **declined** (user, 2026-06-18 — current wording judged sufficient, no edit):
  `zettels.md §2` relevance-bar borderline guidance for ML papers; `concepts.md` admission-bar
  carve-out for a paper's own defining vocabulary (ROADMAP candidate-v0.9 items #4–5).
- **v0.8** (2026-06-18) — M2 spec revisions after the first full cold ingest (`docs/m2-stress/attention/`).
  **Literature notes reframed as engaged reading**: no longer a faithful-only,
  high-recall transcription but a reader's notes — *source notes* (faithful, anchored, the
  provenance layer) plus marked *reader notes* (`> question:`/`> comment:`/`> prediction:`/
  `> connection:` asides). Coverage over the whole document, but meaningful, not exhaustive
  (literature-notes.md rewritten; design doc §5.1 and the CLAUDE.md invariant amended to match;
  validity rule 6 split source/reader). **Zettels:** pass 2 may now re-enter the source, not only
  read the lit notes (ingestion.md §1 invariant loosened, provenance preserved); **all hardcoded
  zettel counts removed** — no "≥1 non-distilled per document" target, coverage check softened
  from mandate to prompt (reverses the v0.4 forcing-function and v0.5/v0.6 coverage mandate);
  zettels framed as capturing ideas *or questions* from the author *or* the reader's own critical
  reading. **Bidirectional linking hardened** after the run produced 4 dup-relation + 6
  inverse-mismatch bugs: explicit "inverse-not-same-label / only contradicts+parallels symmetric /
  one-relationship-per-pair" rules and a worked both-ends example (links.md §2–3); sweep step
  (ingestion.md §2 step 4) given four reconcile rules; validity rule 4 extended to one-per-pair.
  Validated by a fresh cold ingest (`docs/m2-stress/attention-v0.8/`): literature notes now
  engaged (59 source + 23 reader notes), 12 zettels with 11 non-distilled, and the link graph
  clean (0 integrity bugs, vs. 4+6 in the v0.7 run). Follow-up clarifications from that run:
  reader-note blocks are citable in `## Sources`; "forward-going" links may carry an inverse
  label at draft time; `open-question` added as a `kind:` value.
- **v0.7** (2026-06-16) — M2 step 1: the reading strategy promoted out of `ingestion.md §1` into
  its own file, [spec/reading.md](spec/reading.md), and made concrete. Reading is framed as
  **navigation, not a scan** — linear by default, with non-linear moves (reconcile back, verify
  forward, re-read) as a natural part of understanding, *not* an encouragement to read out of
  order. The load-bearing discipline is **metabolize-before-advance** (write the region's
  literature notes before fetching more — the forcing function against rapid successive fetches
  with thin reasoning between, observable in the run transcript). Closing discipline stays light
  (recall sweep; load-bearing coverage is checked downstream at zettel time, not via a reading
  ledger). Large documents fall out of the same method — no special windowing. `ingestion.md §1`
  reduced to a pointer.
- **v0.6** (2026-06-15) — Fixes from a second cold-run validation against v0.5 (artifacts in
  `docs/m1-roleplay-sonnet-2/`). The run confirmed v0.5 fixed the link monoculture (4/45 links
  were `extends` vs 38/38 before), covered the decoder, and scoped its claims — then surfaced:
  the `exemplifies`/`generalizes` pair breaks the `-by` inverse convention and must say so
  explicitly (links.md); the bidirectionalization sweep needs "build the full forward-link table
  first" (ingestion.md §2.4); the relevance/coverage balance needed a counter-example
  (training recipe = section-length but correctly excluded — ingestion.md §2.1); the anchoring
  axis is a guardrail, not a positive discriminator (links.md §1); tier-3 session log now has a
  format (brain.md).
- **v0.5** (2026-06-15) — Second user review of the artifacts. **Two-axis link model**
  replaces the `extends` monoculture: anchoring (subsumption triad) ×
  logical relation, with an expanded relation vocabulary and relation-diversity / hierarchy /
  tension health signals (links.md rewritten). **Self-containment** split into its real failure
  modes — *dangling references* (cut, don't crutch) and *unstated scope conditions* (a scoped
  finding must not read as universal) — zettels.md §3. Added a **relevance bar** (central or
  non-obvious; reject noise) and an explicit **central-coverage check** balancing it
  (zettels.md §2, ingestion.md §2). Stronger emphasis on hunting reframing/synthesis/inference/
  tension. (Artifact demonstrations updated; findings round 4 in `docs/m1-roleplay/findings.md`.)
- **v0.4** (2026-06-12) — Fixes from an independent **cold-run validation** (a fresh agent
  ingested the same document following only the spec; artifacts in `docs/m1-roleplay-sonnet/`,
  analysis in `docs/m1-roleplay/findings.md` round 3). Made the pass-2 **bidirectionalization
  sweep** explicit (the "append inverse to A" step cannot be interleaved with drafting when A is
  also in the batch); downgraded dependency-order from a mandate to a convenience (the sweep
  guarantees link completeness regardless of order); added a **concept-vocabulary bootstrapping**
  rule (admit lazily on early documents); turned the richness bar into a soft **forcing
  function** (target ≥1 non-distilled zettel per document; log it when none); allowed multi-kind
  `kind:`.
- **v0.3** (2026-06-12) — Split into files. Major revisions from user review of the M1
  role-play: bidirectional links, contradiction-materialization mechanism
  removed, zettel spec substantially deepened (kinds of zettel, richness bar, self-containment),
  literature-note extraction made high-recall, reading process made explicitly multi-pass.
- **v0.2** (2026-06-12) — Role-play revisions: dependency-ordered pass 2, no-forced-links rule,
  block-ID insertion semantics, concept admission bar.
- **v0.1** (2026-06-12) — Initial draft.

## One-paragraph orientation

The kasten is the sole home of world-knowledge, as a network of **atomic claims** (zettels)
in the agent's own words, each tracing through **literature notes** to a **document span**.
Compounding value lives in zettels and the **links** between zettels. Artifacts like **structure notes** 
and **tags** help keep the zettelkasten scalable and maintainable at scale (this is a system that should be 
able to scale to tens of thousands of notes). Scaling a Zettelkasten while maintaining navigability and 
interpretability requires a consistent, organized standard, which this doc details.   
