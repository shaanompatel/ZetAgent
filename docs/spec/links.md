# Spec — Links

Links are where the kasten's compounding value lives (design doc §1, §3). Every link is
**typed**, **justified**, and **bidirectional** (Decision #5R). No bare links anywhere.

## 1. Relations and their inverses

A link records one relationship, materialized at both notes. The relation has a name from each
side; the justification at each end is phrased from that note's perspective.

| Forward (written at the *newer* note B → A) | Inverse (recorded at A) | Symmetric? | Justification must name |
|---|---|---|---|
| `extends` | `extended-by` | no | what B adds to A |
| `contradicts` | `contradicts` | yes | the incompatibility |
| `instance-of` | `generalizes` | no | the generalization step |
| `parallels` | `parallels` | yes | **the shared structure, not the resemblance** |
| `prerequisite` | `prerequisite-for` | no | the dependency |

Symmetric relations (`contradicts`, `parallels`) use the same name at both ends. Asymmetric
relations use the inverse label at the target so each note reads correctly on its own (A's file
says `extended-by [[B]]`, not `extends [[B]]`).

The vocabulary is deliberately small and deliberately **incomplete**: there is no
"related"/"see-also"/"sibling" relation. Claims that merely co-inhabit a topic are not linked
pairwise — that is what structure notes are for (see [structure-notes.md](structure-notes.md)).

## 2. Bidirectional materialization

When the agent decides note B links to existing note A:

1. Write the forward link in B's `## Links`: `- <relation> [[A]] — <why, from B's side>.`
2. Append the inverse link in A's `## Links`: `- <inverse> [[B]] — <why, from A's side>.`

Both justifications are required and must each say something specific. The discipline value:
being forced to articulate the link *from A's side too* is the honesty check — if you cannot
write a true, specific reason a reader of A would want B, the link is not real and should not be
made. (This is why bidirectionality is worth the bounded edit to A — design doc §5.2.)

Appending the inverse line to A is permitted by the zettel immutability rule
([zettels.md](zettels.md) §8): the `## Links` section is append-only; A's claim is untouched.

## 3. `parallels` discipline

`parallels` is the loosest relation and the natural dumping ground for lazy links. A
`parallels` justification must name the **shared structure** (the common mechanism or
abstraction), not merely assert resemblance. "Both involve attention" fails; "both bound recall
by the size of a fixed-capacity state" passes. The kasten-wide `parallels` base rate is a
tracked health signal (design doc §7) — a rising rate signals lazy linking.

## 4. Quality bar

Every link (each end) must survive two questions:

1. *Would a reader of this note genuinely want the other?*
2. *Does the justification say something specific?* ("related to," "also discusses," "see also"
   fail.)

**No link beats a forced link.** When no relation honestly fits but two claims feel connected,
make no link and note the cluster for a possible future structure note. A stretched `parallels`
written to express vague topical kinship is the exact lazy-link failure mode the discipline
exists to prevent.

## 5. Traversal

Because links are materialized at both ends, traversal reads a note's `## Links` and gets both
its outbound and inbound edges directly from the file — no separate backlink-grep step is
required for correctness (it remains a useful belt-and-suspenders audit in gardening). Obsidian's
backlink pane will also show any link, and its graph view renders the network.
