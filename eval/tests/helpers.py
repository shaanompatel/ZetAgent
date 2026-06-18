from pathlib import Path

CONCEPTS = """---
type: concepts
---

# Concept vocabulary

- **attention** — output as a sum of values weighted by query-key compatibility. *aliases:* dot-product attention
- **path-length** — number of hops between positions. *aliases:* connectivity
"""

LIT_SRC = """---
type: literature
source-file: corpus/src.pdf
title: "Src"
authors: [A]
year: 2020
ingested: 2026-06-18
status: distilled
---

# Src — literature notes

## §1 (p.1)

- Self-attention links all positions directly. (p.1, §1) ^src-01
- Attention is a weighted sum of values. (p.1, §1) ^src-02
  > comment: feels like content addressing. ^src-03
"""

ZET_A = """---
type: zettel
concepts: [attention]
created: 2026-06-18
kind: reframing
---

# Attention is content-addressing

Attention retrieves values by query-key similarity rather than by position, a soft form of associative lookup.

## Links

- generalizes [[self-attention-connects-all-positions]] — the constant-hop connectivity is one instance of content-addressing's position-blind retrieval.

## Sources

- [[src#^src-02]]
"""

ZET_B = """---
type: zettel
concepts: [path-length]
created: 2026-06-18
kind: distilled
---

# Self-attention connects all positions in constant hops

Self-attention relates every position to every other in a fixed number of steps, independent of distance.

## Links

- exemplifies [[attention-is-content-addressing]] — constant-hop connectivity is a concrete case of position-blind content-addressing.

## Sources

- [[src#^src-01]]
"""


def write_kasten(root, zettels=(), litnotes=(), structures=(), concepts=None, brain_core=None):
    root = Path(root)
    (root / 'kasten' / 'zettels').mkdir(parents=True, exist_ok=True)
    (root / 'kasten' / 'literature').mkdir(parents=True, exist_ok=True)
    (root / 'kasten' / 'structure').mkdir(parents=True, exist_ok=True)
    for slug, text in zettels:
        (root / 'kasten' / 'zettels' / f'{slug}.md').write_text(text)
    for slug, text in litnotes:
        (root / 'kasten' / 'literature' / f'{slug}.md').write_text(text)
    for slug, text in structures:
        (root / 'kasten' / 'structure' / f'{slug}.md').write_text(text)
    if concepts is not None:
        (root / 'kasten' / 'concepts.md').write_text(concepts)
    if brain_core is not None:
        (root / 'brain').mkdir(parents=True, exist_ok=True)
        (root / 'brain' / 'core.md').write_text(brain_core)
    return root


def valid_kasten(root):
    """A minimal kasten that passes every hard check (exit 0)."""
    return write_kasten(
        root,
        zettels=[('attention-is-content-addressing', ZET_A),
                 ('self-attention-connects-all-positions', ZET_B)],
        litnotes=[('src', LIT_SRC)],
        concepts=CONCEPTS,
    )
