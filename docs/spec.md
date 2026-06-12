# Spec — Zettelkasten Knowledge Agent (v0.2, M1 — revised after role-play validation)

Operational specification for file formats, naming, procedures, and disciplines.
The design doc (`zettelkasten-knowledge-agent-design.md`) is authoritative on rationale;
this document is authoritative on mechanics. Conflicts between the two are bugs — surface them.

---

## 1. Repository layout

```
corpus/                     source documents (read-only, gitignored)
kasten/
  zettels/                  one file per zettel (atomic claim)
  literature/               one file per ingested document
  structure/                structure notes (MOCs), lazy
  concepts.md               the controlled concept vocabulary (single canonical file)
brain/
  core.md                   tier 1 — always-in-context, ≤100 lines
  topics/                   tier 2 — agent-centric topic files, loaded on demand
  log/                      tier 3 — append-only session logs
  inbox.md                  task-time eureka capture, drained by consolidation
src/                        plugin implementation
eval/                       harness, question sets, baselines, results
```

Every kasten and brain markdown file carries a `type:` frontmatter field
(`zettel | literature | structure | concepts | brain-core | brain-topic | brain-log | brain-inbox`)
so any class of file is enumerable with one grep.

## 2. Zettels

### 2.1 Naming convention (load-bearing for dedup)

The filename **is the claim**, kebab-case, no `.md`-stripped ceremony:

- It must be a **complete declarative assertion** — subject + predicate.
  `attention-is-content-addressing.md` ✓; `attention.md` ✗ (topic, not claim);
  `notes-on-attention.md` ✗.
- It must use **canonical terms from `concepts.md`** wherever a canonical term exists
  for what it mentions. (This is what makes filename grep a real dedup pass.)
- Target ≤ 9 words. If the claim doesn't fit, the note is probably not atomic — split it.
- Lowercase a–z, digits, hyphens only.

A `ls kasten/zettels/` must read as an inventory of what the kasten claims.

### 2.2 File format

```markdown
---
type: zettel
concepts: [attention, content-addressing]   # 2–5 canonical tags from concepts.md
created: 2026-06-12
contradicted-by: []                         # maintained by gardening only (§7)
---

# Attention is content-addressing over a learned key-value store

3–10 sentences elaborating the single claim, in the agent's own words.
No quotes — ever. No second claim — if one appears, it becomes its own zettel.
May mention context ("in transformer architectures...") but must not drift into
topic-summary writing.

## Links

- extends [[older-claim-title]] — one sentence saying *what this adds to that*.
- contradicts [[other-claim-title]] — one sentence naming the incompatibility.

## Sources

- [[attention-is-all-you-need#^aiayn-07]]
- [[attention-is-all-you-need#^aiayn-12]]
```

Rules:

- **H1 restates the claim** in natural prose (the filename's readable twin).
- **`## Links`** — zero or more lines, each exactly:
  `- <relation> [[target]] — <one-sentence justification>.`
  Greppable as `^- (extends|contradicts|instance-of|parallels|prerequisite) \[\[`.
  Links live in the body (not frontmatter) so Obsidian's graph and backlink pane see them.
- **`## Sources`** — one or more block-reference links into literature notes (§3).
  Every zettel must have at least one. This is the provenance chain: zettel → literature
  note block → document span. A zettel with an empty Sources section is invalid.
- `concepts:` tags come only from `concepts.md`. A tag not in the vocabulary is invalid.

### 2.3 Atomicity test

A zettel is one claim. Heuristics for "this is going wrong":

- The title needs an "and".
- The body has more than one idea that could be linked to independently.
- The note is accreting sections. (Zettels have exactly the three sections above.)
- You're tempted to update it when reading a *new* document — new evidence about an old
  claim is a new zettel that `extends` or `contradicts` the old one, not an edit.
  (Zettels are immutable after creation except for gardening's mechanical edits, §7.)

## 3. Literature notes

One file per ingested document: `kasten/literature/<doc-slug>.md`, where `<doc-slug>`
matches the corpus filename (minus extension).

```markdown
---
type: literature
source-file: corpus/attention-is-all-you-need.pdf
title: "Attention Is All You Need"
authors: [Vaswani, Shazeer, Parmar, "..."]
year: 2017
ingested: 2026-06-12
status: pass1            # pass1 → distilled (after pass 2 completes)
---

# Attention Is All You Need — literature notes

Notes appear in document order. Each is atomic-ish, faithful to the source,
and carries (a) a page/section anchor and (b) an Obsidian block ID for inbound links.

- The paper replaces recurrence entirely with attention; motivation is
  parallelization across sequence positions. (p.1–2, §1) ^aiayn-01
- Scaled dot-product attention divides scores by √d_k to counter softmax
  saturation at large d_k. (p.4, §3.2.1) ^aiayn-02
- > "exact quote only when wording itself matters" (p.5, §3.3) ^aiayn-03
```

Rules:

- **Faithful, not interpretive.** Pass 1 records what the document says, including
  things that seem unimportant; distillation judgment is deferred to pass 2.
- **Anchor format:** `(p.<page>, §<section>)` — page mandatory, section when available.
  The anchor must point at a span that actually supports the note
  (this is what anchor-to-span verification checks in M2).
- **Block IDs:** `^<docabbrev>-<seq>` (e.g. `^aiayn-07`), stable forever — zettels link to them.
  Never renumber. IDs are assigned in *creation* order: if a missed note is later inserted
  mid-document, it takes the next unused number, so IDs may appear non-monotonic in the file.
  That is correct; renumbering to restore order is forbidden.
- **Quotes:** allowed here only, sparingly, as markdown blockquotes — used when exact wording
  matters, never as a substitute for restating.

## 4. The concept vocabulary — `kasten/concepts.md`

The single canonical vocabulary. A concept not in this file does not exist.

```markdown
---
type: concepts
---

# Concept vocabulary

One entry per concept, alphabetical. Format (one line, greppable):

- **attention** — weighting of value vectors by query–key similarity. *aliases:* self-attention, dot-product attention
- **content-addressing** — retrieval keyed on content similarity rather than position. *aliases:* associative retrieval, soft lookup, kv-matching
```

Rules:

- **Entry format:** `- **<canonical>** — <one-line definition>. *aliases:* <comma list>`
  Canonical names are kebab-case-safe (usable in filenames and tags).
- **Search-before-create applies to concepts.** Before adding a concept: grep canonical
  names *and* alias lists for the term and near-synonyms. Adding a synonym of an existing
  concept as a new entry is the vocabulary failure mode.
- Aliases exist to serve grep: when a document uses different words for a known concept,
  add the document's term to the alias list (a cheap, append-only edit).
- **Admission bar:** a new concept must plausibly be carried by **two or more zettels**
  across the corpus; otherwise tag with the nearest more-general existing concept.
  (Narrow one-off concepts are vocabulary rot in seed form.)
- **Hygiene (gardening duty, §7):** merge synonymous entries (re-tagging affected zettels);
  prune concepts no zettel uses; flag entries whose definitions have drifted from how
  zettels actually use them. Vocabulary size should grow sublinearly with documents —
  superlinear growth is a rot signal.

## 5. Links

### 5.1 Relations

| Relation | Meaning | Justification must name |
|---|---|---|
| `extends` | refines, deepens, or continues the target claim | what is added |
| `contradicts` | asserts something incompatible with the target | the incompatibility |
| `instance-of` | this claim is a concrete case of the target's general claim | the generalization step |
| `parallels` | structural analogy, typically cross-domain | **the shared structure, not the resemblance** |
| `prerequisite` | the target must be understood for this claim to make sense | the dependency |

`parallels` is the lazy-link dumping ground; its kasten-wide base rate is a tracked
health signal (design doc §7). A `parallels` justification that says "both involve X"
without naming the common mechanism fails review.

### 5.2 Directionality (Decision #5)

- Links are **one-way, written at the newer note**. Older notes are never edited to add
  forward-links.
- **Traversal must treat backlinks as first-class edges**: at every note visited, the agent
  greps the kasten for `[[this-note-title]]` and considers inbound links equally with
  outbound ones. A traversal that only follows outbound links is non-conforming.
- Exception: `contradicts`. Gardening **materializes contradiction-backlinks** into the
  older note's `contradicted-by:` frontmatter list — a bounded, mechanical edit. This is
  the only way one note's body/frontmatter changes because of another note's existence.

### 5.3 Link quality bar

Every link must survive two questions: *would a reader of A genuinely want B?* and
*does the justification say something specific?* Justifications like "related to" or
"also discusses" fail. No bare links anywhere in the kasten.

**No link beats a forced link.** The relation vocabulary is deliberately incomplete:
in particular there is no "sibling"/"related" relation for claims that merely co-inhabit
a topic or argument. That co-membership is the job of structure notes (§6.4), discovered
later — not of a stretched `parallels` written at ingestion time.

## 6. Procedures

### 6.1 Search-before-create (Decision #10)

Before creating **any** new zettel:

1. **Canonicalize.** Extract the candidate claim's 2–5 concepts; map each through
   `concepts.md` (canonical names *and* aliases). New concept → run vocabulary
   search-before-create first (§4).
2. **Title grep.** Grep `kasten/zettels/` filenames for each canonical term and its aliases.
3. **Tag grep.** Grep zettel frontmatter for the canonical tags; collect every zettel
   sharing ≥1 tag, ranked by overlap count.
4. **Decide.** Read the top candidates (≤10 full reads), then explicitly choose:
   - **link** — distinct claim, related: create new zettel with typed link(s);
   - **extend** — same territory, new angle: create new zettel with `extends`;
   - **merge** — same claim, better/worse phrasing: do *not* create; if the new phrasing
     is superior, record that in the session log for gardening to act on;
   - **create** — genuinely unconnected (rare after the first documents): create unlinked
     (it shows up in the orphan audit, which is the safety net).

   The decision and a one-line rationale are recorded in the session log (brain tier 3),
   making every dedup judgment auditable.

Escalation (Decision #7): if gardening's near-duplicate rate exceeds the target set in M2,
the disposable embedding index gets built. Pre-committed; no re-litigating.

### 6.2 Ingestion (two-pass)

**Pass 1 — literature notes (faithful).**
Read the document sequentially, producing the literature file (§3) as reading proceeds.
No kasten searches, no linking, no distillation judgment — fidelity and anchors only.
(Chunking/pass mechanics are an M2 design item; this spec constrains the artifact, not
the reading strategy.)

**Pass 2 — zettels (distilled).** With the completed literature file in hand:

1. **Harvest candidate claims.** Walk the literature notes and list candidate atomic
   claims worth keeping — judged for durability ("will this matter beyond this paper?"),
   not coverage. Many literature notes yield no zettel; that is correct behavior, since
   the kasten is a connection layer, not a replacement for sources (design doc §6.2).
2. **For each candidate:** run search-before-create (§6.1) → on link/extend/create, write
   the zettel (§2.2) with Sources pointing at its literature blocks. Process candidates in
   **dependency order** — general claims before their instances/refinements — so links can
   always be written at the newer note. Zettels created earlier in the same batch are
   first-class search and link targets (this is what makes search-before-create meaningful
   on the first document, when the rest of the kasten is empty).
3. **Link pass (the emphasis).** For each newly created zettel, search for link targets
   beyond those found in step 2: tag-overlap grep, title grep, and reading the brain's
   cluster observations. Write typed, justified links at the new note. Budget: read up to
   ~10 candidate targets per new zettel; every link must pass §5.3.
4. **Bookkeeping.** Update `concepts.md` aliases encountered; set the literature file's
   `status: distilled`; append an ingestion entry (documents, zettels created, decisions,
   surprises) to the session log; note emerging clusters in the brain.

**Ordering invariant:** no zettel before its literature notes exist. Pass 2 never reads
the source document directly except to verify an anchor.

### 6.3 Task-time capture (Decision #6)

During knowledge tasks, insights ("eurekas") are **never written into the kasten directly**.
They are appended to `brain/inbox.md`:

```markdown
---
type: brain-inbox
---

- 2026-06-12 | candidate claim: ssm state size bounds recall the way kv-cache size does | context: answering Q3, comparing mamba-study to attention paper
```

The **consolidation pass** (M4) drains the inbox: each item goes through full
search-before-create at a calm moment and becomes a zettel, a tier-2 brain note
(if agent-centric), or is discarded with a logged reason. The inbox is append-only
between consolidations; consolidation removes processed items.

### 6.4 Structure notes (lazy)

Created **only** when the brain's observations record a cluster (e.g., ≥5 zettels repeatedly
co-traversed or sharing dense links). Never preemptively, never during ingestion of the
documents that formed the cluster.

```markdown
---
type: structure
prompted-by: "brain/log/2026-06-20-1.md — cluster observation: recurrence-vs-attention tradeoffs"
created: 2026-06-20
---

# Recurrence vs. attention tradeoffs

One paragraph on what this cluster is.

- [[attention-is-content-addressing]] — entry point; the core mechanism claim.
- [[ssm-state-is-lossy-compression-of-history]] — the opposing memory model.
```

Each listed link carries a one-line role description (not a typed relation — structure
notes are navigation, not claims). `prompted-by:` must cite the observation that justified
creation; a structure note that can't cite one shouldn't exist.

## 7. Gardening duties (procedure built in M6; spec'd here for completeness)

- **Orphan audit:** zettels with no links in either direction → find homes or flag.
- **Near-duplicate audit:** sample tag-overlapping zettel pairs; measure dup rate
  (this is the embedding-index trigger metric).
- **Merge execution:** for confirmed duplicates, merge bodies, keep the better title, grep
  and rewrite all inbound links to the survivor, delete the loser. (The one sanctioned
  note-deletion path.)
- **Link audit:** sample links; justifications must still pass §5.3.
- **Contradiction materialization:** for every `contradicts` link, ensure the target's
  `contradicted-by:` frontmatter lists the source.
- **Vocabulary hygiene:** §4.
- **Brain hygiene (M4+):** tier-1 cap enforcement by demotion; tier-2 merge; promotion-rule
  sweep (no world-claims living in the brain).

## 8. Brain files (built in M4; formats fixed here so earlier milestones can log correctly)

- **`brain/core.md`** (tier 1) — hard cap 100 lines. Sections: `## Current focus`,
  `## User`, `## Active threads`, `## Pointers` (into tier 2/kasten structure notes).
  Eviction: oldest-untouched entries demoted to tier-2 files during consolidation.
- **`brain/topics/<slug>.md>`** (tier 2) — agent-centric observations on one area:
  cluster formation, construction insights, cross-domain hunches. **No world-claims**
  (promotion rule): if an entry asserts something about the world rather than about the
  kasten/user/work, consolidation promotes it to a zettel and leaves a pointer.
- **`brain/log/<YYYY-MM-DD>-<n>.md`** (tier 3) — append-only per-session log: what was
  ingested/answered, search-before-create decisions (§6.1), surprises, observations.
  Never edited after the session.
- **`brain/inbox.md`** — §6.3.

## 9. Validity rules (one-glance checklist)

A kasten state is valid iff:

1. Every zettel has ≥1 `## Sources` block-reference into a literature note.
2. Every zettel's `concepts:` tags all exist in `concepts.md`.
3. Every `## Links` line has a relation from §5.1 and a non-empty justification.
4. No quotes outside literature notes.
5. Every literature note line has a page anchor and block ID.
6. Every structure note cites a `prompted-by:` observation.
7. `brain/core.md` ≤ 100 lines; no world-claims in any brain file (post-M4).

These rules are the basis for the M2 harness's mechanical checks.
