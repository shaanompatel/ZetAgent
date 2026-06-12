# M1 role-play findings — manual ingestion of attention-is-all-you-need.pdf

One document ingested end-to-end by hand following `docs/spec.md` v0.1.
Artifacts mirror the kasten layout under `docs/m1-roleplay/` (the real `kasten/`
stays clean for M2's pipeline output). Each finding states the spec consequence.

## F1 — First-document ingestion degenerates search-before-create (spec gap → fixed)

With an empty kasten, §6.1 steps 2–3 have nothing to grep; the only dedup
surface is the same batch of candidate claims. Two things mattered in practice:
(a) processing candidates in **dependency order** (general claims before their
instances) so links could be written at the newer note without violating
directionality — e.g. the path-length principle had to exist before the
constant-hops zettel could declare it a `prerequisite`; (b) treating same-batch
zettels as first-class search/link targets. **Spec change: §6.2 pass 2 now
mandates dependency-ordered processing and names same-batch zettels as valid
targets.**

## F2 — The relation vocabulary has no "sibling" relation, and that's fine (spec clarified)

Zettels 1 (parallelism) and 4 (path length) are two independent advantages of
the same mechanism. No relation in §5.1 honestly covers "co-members of an
argument"; the tempting move was a vague `parallels`, which is precisely the
lazy-link failure the design doc warns about. The correct resolution was **no
link** — co-membership is what structure notes are for, once the cluster is
observed. **Spec change: §5.3 now states explicitly that no link beats a forced
link and that topical co-membership belongs to structure notes.**

## F3 — Block-ID stability vs. insertion (spec ambiguity → fixed)

I numbered `^aiayn-NN` sequentially while reading. If pass 1 later inserts a
missed note mid-document, sequential renumbering would break inbound zettel
links. **Spec change: §3 now states IDs are assigned in creation order and may
appear non-monotonic in the file after insertions; never renumber.**

## F4 — Concept admission needs a bar (spec gap → fixed)

Writing `concepts.md` from one paper, the temptation is narrow entries
(softmax-saturation, weight-tying). Rule that worked: admit a concept only if
**two or more zettels could plausibly carry it** across the corpus; otherwise
use the nearest more-general concept. 11 concepts from document 1 feels right;
superlinear growth stays the rot signal. **Spec change: §4 hygiene now includes
the ≥2-plausible-zettels admission bar.**

## F5 — Harvest ratio and rejection logging worked as designed

29 literature notes → 8 zettels (~28%). The rejected candidates (results
tables, training recipe, parsing generalization) were easy calls once "will the
rest of this corpus link to it?" was the criterion — but only because the
corpus is known. Logging rejections with reasons (session log) cost little and
reads as the right audit surface. No spec change; M2 should measure whether the
ratio holds for the pipeline.

## F6 — Reading mechanics (input to M2's chunking design)

An ~11-page read covered all substantive content in one pass; references and
appendix figures were safely skipped. Pass 1 notes were writable in document
order without lookback. Larger documents (nemotron.pdf is ~5MB) will need the
explicit chunked-pass design M2 already owns.

## F7 — Anchors are coarse where density is high (accepted, watch in M2)

`(p.6, Table 1)` anchors three different zettels; page+section granularity is
sometimes one anchor for several claims. Acceptable for provenance (the span
does support each claim), but anchor-to-span verification in M2 should expect
many-claims-per-anchor rather than 1:1.

## Verdict

The spec held up: two-pass ingestion felt natural, the formats were writable
without improvisation, typed-justified links forced real decisions (one lazy
link was caught and rejected by the justification requirement — the discipline
works). Four surgical spec revisions applied; no structural changes needed.
