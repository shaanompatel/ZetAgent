# Spec — Gardening

The kasten upkeep pass. Gardening is the **one sanctioned editor of existing zettels** beyond
append-only link additions ([zettels.md](zettels.md) §8), and the **sole author/curator of
structure notes** ([structure-notes.md](structure-notes.md)). It runs periodically (and on demand)
to keep a *growing* kasten valid, well-linked, well-tagged, and navigable.


## 1. Gardening versus validator

Two separate routines exist relating to zettelkasten health: the validator and the gardening
pass. The two are distinct.
- **The validator** ([validity-script.md](validity-script.md)) runs **every ingest** as the pre-commit
 gate. It performs a series of deterministic checks regarding adherence to spec. It is a "dumb" script 
 that cannot make judgements/detections that require real intelligence. Continuous graph validity 
 (although not necessarily quality) is therefore already guaranteed at commit time; a committed state 
 is always valid.
- **The gardening pass** is a periodically-run, agent-driven routine that is actively focused on 
  kasten quality and organization. It mainly concerns itself with ensuring link quality,
  creating/updating structure notes, and maintaining concepts/tags. While the validation pass is 
  more concerned with raw numbers and pass/fails, this stage is much more about judgement calls.
  One clarification is that the gardening pass can act *on* the validator's findings.

## 2. Cadence

Default trigger: **every ~10 ingested documents** since the last garden, **or ~50 new zettels,
whichever comes first**; plus **on demand** at any time.

## 3. Diff-driven scoping

As the zettelkasten grows, a comprehensive and reasoning-intensive process like gardening quickly
becomes expensive on paper. However, leveraging the versioning system specified in 
[versioning.md](versioning.md) is meant to help considerably. Gardening is partially a **diff-driven** 
process whose first move is to read the diff since the last `garden-<n>` tag — the new/changed zettels, links, 
and concept tags ingested since. The delta provides a good idea of what needs to be done and serves as a 
primary work surface, hopefully keeping this pass sublinear in kasten size. It will probably still be
important to look at more of the kasten than just the diff to get a good global picture (especially for tasks
like cluster detection), but this should at least help. 

## 4. The pass (ordered)

Order matters: establish a valid, well-linked graph first; tags next; structure notes last (they
read a clean graph).

1. **Scope.** `git diff garden-<last>..HEAD`; list the delta.
2. **Validity & integrity.** Run the validator; it must be clean. Repair anything it flags,
   including the misplaced/duplicated-justification class the validator detects
   ([validity-script.md](validity-script.md)).
3. **Linking audit.** Beyond the validator's bidirectional/inverse checks: sample links for the
   [links.md](links.md) §4 quality bar (specific justification, most-accurate relation); 
   repair lazy/forced links — a removed forced link is a valid outcome; *no link beats a forced link*.
   Ensure link types are accurate, and especially not lumped into one type (unless there is good reason).
4. **Concept / tag hygiene.** Evaluate zettel tags and the concept list against the specification
   provided in [concepts.md](concepts.md). Ensure that concepts are being used properly as tags 
   across the zettels. Also ensure the quality of the concept list itself. As described in the spec,
   it may be necessary to split, merge, refactor, etc. concepts. **Run the backfill sweep** on every
   vocabulary change so it reaches retroactively across existing zettels (grep aliases, re-tag).
5. **Structure notes.** Update existing structure notes with new entries if necessary — this includes 
   reviewing and draining each MOC's `## Candidates` section under the dilution guard. Identify 
   new hub topics from the kasten graph (§5) and create the appropriate MOCs.
6. **Orphan audit.** Zettels with no links in either direction → find homes or flag.
7. **Re-validate, then commit.** Gardening edits (merges, re-tags, new links/MOCs) can themselves
   introduce errors, so **run the validator again** ([validity-script.md](validity-script.md)) and
   make it pass before committing — the garden commit is validator-gated exactly like an ingest
   commit. Then commit: `garden: <summary>` + tag `garden-<n>` ([versioning.md](versioning.md)).
   The commit message is the gardening record; the diff is the detail.

## 5. Identifying structure-note (hub) candidates

It is the sole responsibility of the gardening run to **carefully** surface new hub topics
and build the respective structure notes. 

Before doing any work related to structure notes, read and fully understand 
[structure-notes.md](structure-notes.md). This should contain most of the information the gardening 
pass needs to properly find candidates and evaluate candidates. 

## 6. Structure-note maintenance

Per [structure-notes.md](structure-notes.md), a core focus is to keep existing structure notes up 
to date as new zettels are added. This includes reviewing the `## Candidates` queue, although you should
treat that queue as a **supplementary convenience**, not a comprehensive list of what should be added
to the note — please do your own investigation. 

Your job also includes edits to structure notes beyond just append operations. This specifically refers
to operations like split, merge, retire, drift. You should again see the more detailed writeup on
structure notes for more info on this. 

## 7. What gardening must not do

- **Ingest** new documents, or rewrite a literature note's source content.
- **Mint a structure note from an ingesting agent's in-the-moment view** — hub topics are
  identified by *gardening* from the graph after the fact (a single rich document may still warrant
  one; what is barred is the ingesting agent asserting it, not single-document origin).
- **Feel inclined to make changes** Do not force any edits that aren't 100% justified. Especially 
  with structure notes and concept list work, it is good to be conservative (especially when the 
  zettelkasten is small).
