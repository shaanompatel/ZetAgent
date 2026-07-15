# Spec — Ingestion

Ingestion refers to the full process of reading, interpreting, zettel-izing, and linking.
Ingestion is the main driving force behind growing and enriching the kasten.  

## 1. Two-pass ingestion

**Pass 1 — literature notes (engaged reading).** Read the document per [reading.md](reading.md), producing the
literature file: faithful source notes covering the document's substance, plus your own marked
reader notes (comments, questions, predictions, connections — [literature-notes.md](literature-notes.md)).
No kasten searches, no linking, no zettel-selection judgment yet — read thoughtfully and cover
what matters, not exhaustively.

**Pass 2 — zettels (distilled + synthesized).** With the literature file in hand — *read and
explore it*, and re-enter the source as needed to reread or clarify. Also feel free to look at
some existing zettels in the zettelkasten, as they could serve as a jumping-off-point for new zettels:

1. **Harvest candidate ideas/claims/questions.** Read and explore the literature notes — both the
   source notes and your own reader notes. Since literature notes are anchored, it is easy and
   useful to jump back into the source text if needed to clarify or deepen understanding. Also consider 
   exploring relevant parts of the existing zettelkasten to see if any idea could manifest from the
   relation to existing zettels. The goal in this stage is to find facts, ideas, insights, questions, etc. 
   worth keeping and judged by **durability and richness** ("is this genuinely interesting? will this potentially 
   matter beyond the scope of this document? does it add a thought, or just compress a sentence?"). 
   See [zettels.md](zettels.md) for more information on zettel quality standards. Many literature notes 
   yield no zettel; that is correct (the kasten is a connection layer, not a coverage replacement). 
   **Lead with the rich kinds:** before walking the notes for distilled claims, ask "what is the 
   interesting / non-obvious thing this document lets me say?" — synthesis across several notes, 
   abstractions future documents could attach to, inferences the evidence supports, tensions, open 
   questions. The non-distilled kinds are the high-value output and take critical thinking and curiosity; 
   hunt for them, don't stumble into them. Apply the **relevance bar** ([zettels.md](zettels.md) §2): 
   reject obvious/incidental claims even when atomic, true, and sourced — they are noise.

   **There is no quota — no minimum and no maximum.** The number of zettels follows the number of
   genuine insights, ideas, and questions the material raises: a rich document yields many, a thin
   one few. Do not manufacture zettels to hit a count, and do not cap them. (A document that
   produced *only* distilled zettels usually means you didn't engage critically — a prompt to look
   again, not a rule to log.) As a final pass, glance over the source's central mechanisms: if a
   load-bearing idea prompted *no* zettel, look again — did nothing about it seem worth saying? If
   there is genuinely no important point to make, leaving it in the literature notes is fine;
   coverage is a prompt, not a quota. *Worked distinction:* "central machinery" means a
   load-bearing idea of the source (the Transformer's decoder — causal masking, the
   train-time/inference-time asymmetry — qualifies); it does **not** mean everything the paper
   spends a section on (the training recipe — optimizer, warmup, dropout rate — is operational
   detail, correctly left in the literature notes). The test is "would this matter beyond this
   paper?" and "how central is this idea to the source?", not "how much space did the source give it?"

2. **Draft the zettels.** For each rough candidate, you now refine and draft the main zettel content.
   Before going any further, you need to ensure that none of these proposed zettels are duplicates or
   redundant with existing notes - throw out any such candidates. Next, elaborate from a rough, short idea 
   to a full zettel body. This is where you enrich the idea and also the final point at which you can
   dispose of the candidate before it becomes a permanent, uneditable note. In addition to filling the body,
   you can also fill the frontmatter and the `## Sources` section with the responsible literature blocks. 
   The frontmatter includes zettel tags, which follow the convention outlined in [concepts.md](concepts.md). Any tag used
   must already be a canonical entry in `concepts.md` at the moment you write it onto the zettel —
   mint missing concepts inline, as part of drafting this zettel, rather than deferring
   concepts.md updates to a later pass. After this point, the new zettel markdowns 
   (with descriptive filenames) should exist, with only the links section still being unpopulated. 

3. **Link pass (the emphasis).** The almost finalized zettels now exist, but they are not yet
   integrated with the existing zettelkasten. This stage is responsible for finding and materializing
   the links between each new zettel and the existing zettels (as well as the other new zettels in the batch). 
   See [links.md](links.md) for comprehensive linking conventions and quality standards. Quality 
   standards are very important, and you should prioritize no link over a low-quality link every time. 
   Some links may be obvious (for example, if the new zettel was inspired by an existing zettel to begin with),
   but others will require more extensive search and reasoning. To make this process efficient, it can be useful 
   to use the many available query/navigation tools: zettel content grep, descriptive filenames, tags, and 
   structure notes. These techniques are especially important for larger zettelkastens.

   Links in the zettelkasten are bidirectional. So, for every outgoing link you make, immediately 
   materialize the inverse link in the target zettel. This includes adding justification. It is 
   important that all new zettels exist (from step 2) before performing this linking pass so that
   you don't run into this issue: when you draft zettel B you usually cannot yet append to a target A 
   that is also being created this batch. Some other tips:
   - **Use the inverse label, never the same label.** For an asymmetric relation, the other end
     takes the *inverse* (`extends`→`extended-by`, `contextualizes`→`contextualized-by`,
     `exemplifies`→`generalizes`). Writing `extended-by` at *both* ends — or `contextualizes` at
     both ends — is the single most common sweep bug. Only `contradicts` and `parallels` are
     symmetric (same label both ends)
   - **Append the inverse only if it is not already present.** If the target already carries the
     correct inverse as its own forward link, the edge is complete — do not add a duplicate.
   - **One relationship per pair.** Each unordered pair of zettels carries at most one
     relationship. If you find two different relations between the same pair, one is stale —
     resolve to the single correct one.
   - **A correction touches both ends.** If you change a link's relation (e.g. you wrote
     `extended-by` but it should be `generalizes`), fix it at *both* notes and **delete the stale
     line** — a left-over old label is exactly the dup-relation bug above.

4. **Bookkeeping.** The main edits are done. The ingestion process does not handle maintenance of
   structure notes (that responsibility belongs to the gardening process), but you can still provide
   suggestions if you feel a new zettel belongs to an existing structure note. This power is not
   to be overused, but you can simply append a **candidate line** (a plain `- candidate: <slug> — …`
   bullet, **never a `[[wikilink]]`**) to an existing MOC's `## Candidates (unreviewed)` section
   ([structure-notes.md](structure-notes.md)); it never creates or curates one. The gardening phase
   will then review these and potentially factor them into the decisions made. 

   The other part of bookkeeping is to ensure that the zettelkasten still meets spec after all the
   additions. Run the validity script, which does a comprehensive check of adherence to many
   rules/conventions. The script will give feedback if there are any critical issues, and you must then
   address those issues as per the spec. The validator must pass before moving on to the last step.
  
5. **Commit.** Commit the updated kasten as a single `ingest: <doc-slug> (+…)` commit
   ([versioning.md](versioning.md)). It is critical that every kasten committed has
   passed the validity script. 
