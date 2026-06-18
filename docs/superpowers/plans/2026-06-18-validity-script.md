# Validity / Health Script Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build `eval/validate.py`, a deterministic checker that validates a kasten against the spec (hard gate) and reports health signals, per `docs/spec/validity-script.md`.

**Architecture:** A single stdlib-only Python module. One parse pass builds an in-memory `Kasten` model; independent `check_*` functions each return a list of `Finding`s (severity `error` or `flag`); `run()` aggregates them; `main()` prints a grouped report and exits non-zero if any `error` exists. Tests are pytest-based (dev-only dependency) and build tiny throwaway kastens in `tmp_path`.

**Tech Stack:** Python 3.12 standard library (`re`, `dataclasses`, `pathlib`, `statistics`, `collections`, `sys`). Tests: pytest 9.

---

## File structure

- `eval/validate.py` — the whole script: model dataclasses, constants (relation/inverse maps, regexes), parsing functions, `check_*` functions, health functions, `run()`, `main()`. One file keeps it inspectable and bundleable (M7).
- `eval/tests/conftest.py` — puts `eval/` and `eval/tests/` on `sys.path` so tests can `import validate` and `import helpers`.
- `eval/tests/helpers.py` — `write_kasten(...)` and `valid_kasten(...)` plus the canonical valid-file text constants that violator tests mutate.
- `eval/tests/test_validate.py` — unit tests (one valid + one violator per rule) and integration smoke tests against the two `docs/m2-stress/` runs.

Spec amendment (Task 14) also edits: `docs/spec/layout.md`, `docs/zettelkasten-knowledge-agent-design.md`, `CLAUDE.md`, `ROADMAP.md`.

---

## Task 1: Scaffold + frontmatter parser

**Files:**
- Create: `eval/validate.py`
- Create: `eval/tests/conftest.py`
- Test: `eval/tests/test_validate.py`

- [ ] **Step 1: Write the failing test**

Create `eval/tests/conftest.py`:

```python
import sys
import pathlib

here = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(here))           # for `import helpers`
sys.path.insert(0, str(here.parent))    # for `import validate`
```

Create `eval/tests/test_validate.py`:

```python
import validate


def test_parse_frontmatter_scalar_list_quoted():
    fm = validate.parse_frontmatter(
        'type: zettel\n'
        'concepts: [attention, path-length]\n'
        'title: "Attention Is All You Need"\n'
        'kind: reframing\n'
    )
    assert fm['type'] == 'zettel'
    assert fm['concepts'] == ['attention', 'path-length']
    assert fm['title'] == 'Attention Is All You Need'
    assert fm['kind'] == 'reframing'


def test_split_frontmatter_returns_body_and_start_line():
    text = '---\ntype: zettel\n---\n\n# Title\n\nbody\n'
    fm, body, body_start = validate.split_frontmatter(text)
    assert fm['type'] == 'zettel'
    assert body.splitlines()[0] == ''
    assert body_start == 4  # 1-indexed absolute line of first body line


def test_split_frontmatter_no_frontmatter():
    fm, body, body_start = validate.split_frontmatter('# Title\nbody\n')
    assert fm == {}
    assert body_start == 1
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python3 -m pytest eval/tests/test_validate.py -v`
Expected: FAIL — `ModuleNotFoundError: No module named 'validate'`.

- [ ] **Step 3: Write minimal implementation**

Create `eval/validate.py`:

```python
#!/usr/bin/env python3
"""Deterministic validity / health checker for the zettelkasten.

Spec: docs/spec/validity-script.md. Standard library only.
"""
from __future__ import annotations

import re
import sys
import statistics
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path


def parse_frontmatter(fm_text: str) -> dict:
    """Parse the YAML subset the spec uses: key: value, [a, b] lists, quotes."""
    fm: dict = {}
    for line in fm_text.splitlines():
        if not line.strip() or ':' not in line:
            continue
        key, _, val = line.partition(':')
        key = key.strip()
        val = val.strip()
        if val.startswith('[') and val.endswith(']'):
            inner = val[1:-1].strip()
            fm[key] = [x.strip().strip('"').strip("'") for x in inner.split(',') if x.strip()]
        else:
            fm[key] = val.strip('"').strip("'")
    return fm


def split_frontmatter(text: str):
    """Return (frontmatter_dict, body_text, body_start_lineno).

    body_start_lineno is the 1-indexed absolute line number of the first body line.
    """
    lines = text.splitlines()
    if lines and lines[0].strip() == '---':
        for i in range(1, len(lines)):
            if lines[i].strip() == '---':
                fm = parse_frontmatter('\n'.join(lines[1:i]))
                body = '\n'.join(lines[i + 1:])
                return fm, body, i + 2
    return {}, text, 1
```

- [ ] **Step 4: Run test to verify it passes**

Run: `python3 -m pytest eval/tests/test_validate.py -v`
Expected: PASS (3 passed).

- [ ] **Step 5: Commit**

```bash
git add eval/validate.py eval/tests/conftest.py eval/tests/test_validate.py
git commit -m "M2: validity script scaffold + frontmatter parser"
```

---

## Task 2: Model + kasten loader + test helpers

**Files:**
- Modify: `eval/validate.py`
- Create: `eval/tests/helpers.py`
- Test: `eval/tests/test_validate.py`

- [ ] **Step 1: Write the test helpers**

Create `eval/tests/helpers.py`:

```python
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
```

- [ ] **Step 2: Write the failing test**

Add to `eval/tests/test_validate.py`:

```python
import helpers


def test_load_kasten_parses_zettels_links_sources(tmp_path):
    root = helpers.valid_kasten(tmp_path)
    k = validate.load_kasten(root)
    assert set(k.zettels) == {
        'attention-is-content-addressing',
        'self-attention-connects-all-positions',
    }
    assert set(k.litnotes) == {'src'}
    assert k.concepts == {'attention', 'path-length'}

    a = k.zettels['attention-is-content-addressing']
    assert a.concepts == ['attention']
    assert a.kinds == ['reframing']
    assert len(a.links) == 1
    assert a.links[0].relation == 'generalizes'
    assert a.links[0].target == 'self-attention-connects-all-positions'
    assert a.links[0].justification != ''
    assert a.has_sources_section is True
    assert a.sources[0].doc == 'src'
    assert a.sources[0].block_id == 'src-02'

    lit = k.litnotes['src']
    assert {'src-01', 'src-02', 'src-03'} <= lit.block_ids
```

- [ ] **Step 3: Run test to verify it fails**

Run: `python3 -m pytest eval/tests/test_validate.py::test_load_kasten_parses_zettels_links_sources -v`
Expected: FAIL — `AttributeError: module 'validate' has no attribute 'load_kasten'`.

- [ ] **Step 4: Write minimal implementation**

Add to `eval/validate.py` (after `split_frontmatter`):

```python
# ---------------------------------------------------------------- model

@dataclass
class LinkLine:
    relation: str
    target: str
    justification: str
    lineno: int


@dataclass
class SourceRef:
    doc: str
    block_id: str
    lineno: int


@dataclass
class Zettel:
    path: Path
    slug: str
    fm: dict
    concepts: list
    kinds: list
    links: list
    sources: list
    blockquotes: list           # (lineno, text) of '> ...' lines in the body
    has_sources_section: bool


@dataclass
class LitNote:
    path: Path
    slug: str
    fm: dict
    block_ids: set
    lines: list                 # (lineno, raw) body lines, for rule 6


@dataclass
class StructureNote:
    path: Path
    slug: str
    fm: dict
    link_targets: list          # (target, lineno)


@dataclass
class Kasten:
    run_dir: Path
    zettels: dict
    litnotes: dict
    structures: dict
    concepts: set
    brain_core: Path = None


# ---------------------------------------------------------------- regexes

LINK_RE = re.compile(r'^-\s+([A-Za-z-]+)\s+\[\[([^\]]+?)\]\]\s*(?:[—–-]\s*(.*\S))?\s*$')
WIKILINK_RE = re.compile(r'\[\[([^\]]+)\]\]')
SRC_RE = re.compile(r'\[\[([^\]#]+)#\^([^\]]+)\]\]')
BLOCKID_RE = re.compile(r'\^([A-Za-z0-9][A-Za-z0-9-]*)')


def _as_list(val):
    if val is None:
        return []
    return val if isinstance(val, list) else [val]


def parse_zettel(path: Path) -> Zettel:
    text = path.read_text()
    fm, body, start = split_frontmatter(text)
    links, sources, blockquotes = [], [], []
    has_sources = False
    section = None
    for offset, line in enumerate(body.splitlines()):
        lineno = start + offset
        stripped = line.strip()
        if stripped.startswith('## '):
            heading = stripped[3:].strip().lower()
            section = heading
            if heading == 'sources':
                has_sources = True
            continue
        if line.lstrip().startswith('>'):
            blockquotes.append((lineno, line.strip()))
        if section == 'links' and stripped.startswith('-'):
            m = LINK_RE.match(stripped)
            if m:
                links.append(LinkLine(m.group(1), m.group(2).strip(),
                                      (m.group(3) or '').strip(), lineno))
            elif '[[' in stripped:
                tm = WIKILINK_RE.search(stripped)
                links.append(LinkLine('', tm.group(1).strip() if tm else '', '', lineno))
        if section == 'sources':
            for doc, bid in SRC_RE.findall(line):
                sources.append(SourceRef(doc.strip(), bid.strip(), lineno))
    return Zettel(path, path.stem, fm, _as_list(fm.get('concepts')),
                  _as_list(fm.get('kind')), links, sources, blockquotes, has_sources)


def parse_litnote(path: Path) -> LitNote:
    text = path.read_text()
    fm, body, start = split_frontmatter(text)
    block_ids = set(BLOCKID_RE.findall(body))
    lines = [(start + i, ln) for i, ln in enumerate(body.splitlines())]
    return LitNote(path, path.stem, fm, block_ids, lines)


def parse_structure(path: Path) -> StructureNote:
    text = path.read_text()
    fm, body, start = split_frontmatter(text)
    targets = []
    for offset, line in enumerate(body.splitlines()):
        if line.strip().startswith('-'):
            m = WIKILINK_RE.search(line)
            if m:
                targets.append((m.group(1).strip(), start + offset))
    return StructureNote(path, path.stem, fm, targets)


def parse_concepts(path: Path) -> set:
    if not path.exists():
        return set()
    names = set()
    for line in path.read_text().splitlines():
        m = re.match(r'-\s+\*\*([^*]+)\*\*', line.strip())
        if m:
            names.add(m.group(1).strip())
    return names


def load_kasten(run_dir) -> Kasten:
    run_dir = Path(run_dir)
    kdir = run_dir / 'kasten'
    zettels, litnotes, structures = {}, {}, {}
    for p in sorted((kdir / 'zettels').glob('*.md')):
        zettels[p.stem] = parse_zettel(p)
    for p in sorted((kdir / 'literature').glob('*.md')):
        litnotes[p.stem] = parse_litnote(p)
    sdir = kdir / 'structure'
    if sdir.exists():
        for p in sorted(sdir.glob('*.md')):
            structures[p.stem] = parse_structure(p)
    concepts = parse_concepts(kdir / 'concepts.md')
    brain_core = run_dir / 'brain' / 'core.md'
    brain_core = brain_core if brain_core.exists() else None
    return Kasten(run_dir, zettels, litnotes, structures, concepts, brain_core)
```

- [ ] **Step 5: Run test to verify it passes**

Run: `python3 -m pytest eval/tests/test_validate.py -v`
Expected: PASS (all tests so far).

- [ ] **Step 6: Commit**

```bash
git add eval/validate.py eval/tests/helpers.py eval/tests/test_validate.py
git commit -m "M2: kasten model + loader + test helpers"
```

---

## Task 3: Rule 2 — concepts vocabulary + the Finding type

**Files:**
- Modify: `eval/validate.py`
- Test: `eval/tests/test_validate.py`

- [ ] **Step 1: Write the failing test**

Add to `eval/tests/test_validate.py`:

```python
def test_rule2_valid_kasten_has_no_concept_errors(tmp_path):
    k = validate.load_kasten(helpers.valid_kasten(tmp_path))
    assert validate.check_concepts(k) == []


def test_rule2_flags_unknown_concept_tag(tmp_path):
    root = helpers.valid_kasten(tmp_path)
    bad = helpers.ZET_A.replace('concepts: [attention]', 'concepts: [made-up-concept]')
    (root / 'kasten' / 'zettels' / 'attention-is-content-addressing.md').write_text(bad)
    findings = validate.check_concepts(validate.load_kasten(root))
    assert len(findings) == 1
    assert findings[0].severity == 'error'
    assert findings[0].rule == 'rule2'
    assert 'made-up-concept' in findings[0].message
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python3 -m pytest eval/tests/test_validate.py -k rule2 -v`
Expected: FAIL — `AttributeError: module 'validate' has no attribute 'check_concepts'`.

- [ ] **Step 3: Write minimal implementation**

Add to `eval/validate.py` (after the model section):

```python
# ---------------------------------------------------------------- findings

@dataclass
class Finding:
    severity: str   # 'error' | 'flag'
    rule: str
    message: str
    location: str = ''


# ---------------------------------------------------------------- checks

def check_concepts(k: Kasten) -> list:
    findings = []
    for z in k.zettels.values():
        for tag in z.concepts:
            if tag not in k.concepts:
                findings.append(Finding(
                    'error', 'rule2',
                    f'concept tag "{tag}" not in concepts.md',
                    f'{z.path.name}'))
    return findings
```

- [ ] **Step 4: Run test to verify it passes**

Run: `python3 -m pytest eval/tests/test_validate.py -k rule2 -v`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add eval/validate.py eval/tests/test_validate.py
git commit -m "M2: rule 2 (concepts vocabulary) check + Finding type"
```

---

## Task 4: Rule 3 — link-line validity (relation + justification)

**Files:**
- Modify: `eval/validate.py`
- Test: `eval/tests/test_validate.py`

- [ ] **Step 1: Write the failing test**

Add to `eval/tests/test_validate.py`:

```python
def test_rule3_valid_kasten_passes(tmp_path):
    k = validate.load_kasten(helpers.valid_kasten(tmp_path))
    assert validate.check_link_lines(k) == []


def test_rule3_flags_unknown_relation(tmp_path):
    root = helpers.valid_kasten(tmp_path)
    bad = helpers.ZET_A.replace('generalizes [[self-attention',
                                'relatesto [[self-attention')
    (root / 'kasten' / 'zettels' / 'attention-is-content-addressing.md').write_text(bad)
    findings = validate.check_link_lines(validate.load_kasten(root))
    assert any(f.rule == 'rule3' and 'relatesto' in f.message for f in findings)


def test_rule3_flags_empty_justification(tmp_path):
    root = helpers.valid_kasten(tmp_path)
    lines = helpers.ZET_A.splitlines()
    out = []
    for ln in lines:
        if ln.startswith('- generalizes'):
            out.append('- generalizes [[self-attention-connects-all-positions]]')
        else:
            out.append(ln)
    (root / 'kasten' / 'zettels' / 'attention-is-content-addressing.md').write_text('\n'.join(out) + '\n')
    findings = validate.check_link_lines(validate.load_kasten(root))
    assert any(f.rule == 'rule3' and 'justification' in f.message for f in findings)
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python3 -m pytest eval/tests/test_validate.py -k rule3 -v`
Expected: FAIL — `check_link_lines` undefined.

- [ ] **Step 3: Write minimal implementation**

Add to `eval/validate.py` constants section (near the regexes):

```python
INVERSE = {
    'exemplifies': 'generalizes', 'generalizes': 'exemplifies',
    'extends': 'extended-by', 'extended-by': 'extends',
    'supports': 'supported-by', 'supported-by': 'supports',
    'qualifies': 'qualified-by', 'qualified-by': 'qualifies',
    'contextualizes': 'contextualized-by', 'contextualized-by': 'contextualizes',
    'prerequisite': 'prerequisite-for', 'prerequisite-for': 'prerequisite',
    'contradicts': 'contradicts',
    'parallels': 'parallels',
}
RELATIONS = set(INVERSE)
SYMMETRIC = {'contradicts', 'parallels'}
```

Add the check (in the checks section):

```python
def check_link_lines(k: Kasten) -> list:
    findings = []
    for z in k.zettels.values():
        for link in z.links:
            if link.relation not in RELATIONS:
                findings.append(Finding(
                    'error', 'rule3',
                    f'invalid or missing relation "{link.relation}" on link to '
                    f'[[{link.target}]]',
                    f'{z.path.name}:{link.lineno}'))
            if not link.justification:
                findings.append(Finding(
                    'error', 'rule3',
                    f'empty justification on link to [[{link.target}]]',
                    f'{z.path.name}:{link.lineno}'))
    return findings
```

- [ ] **Step 4: Run test to verify it passes**

Run: `python3 -m pytest eval/tests/test_validate.py -k rule3 -v`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add eval/validate.py eval/tests/test_validate.py
git commit -m "M2: rule 3 (link relation + justification) check"
```

---

## Task 5: Graph integrity — broken wikilinks + dangling block-refs

**Files:**
- Modify: `eval/validate.py`
- Test: `eval/tests/test_validate.py`

- [ ] **Step 1: Write the failing test**

Add to `eval/tests/test_validate.py`:

```python
def test_integrity_valid_kasten_passes(tmp_path):
    k = validate.load_kasten(helpers.valid_kasten(tmp_path))
    assert validate.check_integrity(k) == []


def test_integrity_flags_broken_wikilink(tmp_path):
    root = helpers.valid_kasten(tmp_path)
    bad = helpers.ZET_A.replace('[[self-attention-connects-all-positions]]',
                                '[[does-not-exist]]')
    (root / 'kasten' / 'zettels' / 'attention-is-content-addressing.md').write_text(bad)
    findings = validate.check_integrity(validate.load_kasten(root))
    assert any(f.rule == 'integrity' and 'does-not-exist' in f.message for f in findings)


def test_integrity_flags_dangling_block_ref(tmp_path):
    root = helpers.valid_kasten(tmp_path)
    bad = helpers.ZET_A.replace('[[src#^src-02]]', '[[src#^src-99]]')
    (root / 'kasten' / 'zettels' / 'attention-is-content-addressing.md').write_text(bad)
    findings = validate.check_integrity(validate.load_kasten(root))
    assert any(f.rule == 'integrity' and 'src-99' in f.message for f in findings)


def test_integrity_flags_block_ref_to_missing_doc(tmp_path):
    root = helpers.valid_kasten(tmp_path)
    bad = helpers.ZET_A.replace('[[src#^src-02]]', '[[nodoc#^x-01]]')
    (root / 'kasten' / 'zettels' / 'attention-is-content-addressing.md').write_text(bad)
    findings = validate.check_integrity(validate.load_kasten(root))
    assert any(f.rule == 'integrity' and 'nodoc' in f.message for f in findings)
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python3 -m pytest eval/tests/test_validate.py -k integrity -v`
Expected: FAIL — `check_integrity` undefined.

- [ ] **Step 3: Write minimal implementation**

Add to `eval/validate.py`:

```python
def check_integrity(k: Kasten) -> list:
    findings = []
    linkable = set(k.zettels) | set(k.structures)
    # link targets resolve to a zettel or structure note
    for z in k.zettels.values():
        for link in z.links:
            if link.target and link.target not in linkable:
                findings.append(Finding(
                    'error', 'integrity',
                    f'broken wikilink [[{link.target}]]',
                    f'{z.path.name}:{link.lineno}'))
    for s in k.structures.values():
        for target, lineno in s.link_targets:
            if target not in k.zettels:
                findings.append(Finding(
                    'error', 'integrity',
                    f'broken wikilink [[{target}]]',
                    f'{s.path.name}:{lineno}'))
    # source block-refs resolve to an existing block id in an existing litnote
    for z in k.zettels.values():
        for src in z.sources:
            lit = k.litnotes.get(src.doc)
            if lit is None:
                findings.append(Finding(
                    'error', 'integrity',
                    f'source ref to missing literature note [[{src.doc}]]',
                    f'{z.path.name}:{src.lineno}'))
            elif src.block_id not in lit.block_ids:
                findings.append(Finding(
                    'error', 'integrity',
                    f'dangling block-ref [[{src.doc}#^{src.block_id}]]',
                    f'{z.path.name}:{src.lineno}'))
    return findings
```

- [ ] **Step 4: Run test to verify it passes**

Run: `python3 -m pytest eval/tests/test_validate.py -k integrity -v`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add eval/validate.py eval/tests/test_validate.py
git commit -m "M2: graph integrity (broken wikilinks + dangling block-refs)"
```

---

## Task 6: Rule 4 — bidirectional links (dup, missing inverse, inverse mismatch, self-link)

**Files:**
- Modify: `eval/validate.py`
- Test: `eval/tests/test_validate.py`

- [ ] **Step 1: Write the failing test**

Add to `eval/tests/test_validate.py`:

```python
def test_rule4_valid_kasten_passes(tmp_path):
    k = validate.load_kasten(helpers.valid_kasten(tmp_path))
    assert validate.check_bidirectional(k) == []


def test_rule4_flags_inverse_mismatch(tmp_path):
    root = helpers.valid_kasten(tmp_path)
    # B says extended-by instead of the correct exemplifies
    bad = helpers.ZET_B.replace('exemplifies [[attention-is-content-addressing]]',
                                'extended-by [[attention-is-content-addressing]]')
    (root / 'kasten' / 'zettels' / 'self-attention-connects-all-positions.md').write_text(bad)
    findings = validate.check_bidirectional(validate.load_kasten(root))
    assert any(f.rule == 'rule4' and 'inverse' in f.message for f in findings)


def test_rule4_flags_missing_inverse(tmp_path):
    root = helpers.valid_kasten(tmp_path)
    # remove B's reciprocal link line entirely
    out = [ln for ln in helpers.ZET_B.splitlines()
           if not ln.startswith('- exemplifies')]
    (root / 'kasten' / 'zettels' / 'self-attention-connects-all-positions.md').write_text('\n'.join(out) + '\n')
    findings = validate.check_bidirectional(validate.load_kasten(root))
    assert any(f.rule == 'rule4' and 'not materialized' in f.message for f in findings)


def test_rule4_flags_duplicate_link_line(tmp_path):
    root = helpers.valid_kasten(tmp_path)
    # A carries a second, conflicting line to the same target (the fixture bug class)
    extra = ('- generalizes [[self-attention-connects-all-positions]] — one instance.\n'
             '- contextualized-by [[self-attention-connects-all-positions]] — duplicate edge.')
    bad = helpers.ZET_A.replace(
        '- generalizes [[self-attention-connects-all-positions]] — the constant-hop '
        "connectivity is one instance of content-addressing's position-blind retrieval.",
        extra)
    (root / 'kasten' / 'zettels' / 'attention-is-content-addressing.md').write_text(bad)
    findings = validate.check_bidirectional(validate.load_kasten(root))
    assert any(f.rule == 'rule4' and 'two link lines' in f.message for f in findings)


def test_rule4_flags_self_link(tmp_path):
    root = helpers.valid_kasten(tmp_path)
    bad = helpers.ZET_A.replace('[[self-attention-connects-all-positions]]',
                                '[[attention-is-content-addressing]]')
    (root / 'kasten' / 'zettels' / 'attention-is-content-addressing.md').write_text(bad)
    findings = validate.check_bidirectional(validate.load_kasten(root))
    assert any(f.rule == 'rule4' and 'self-link' in f.message for f in findings)
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python3 -m pytest eval/tests/test_validate.py -k rule4 -v`
Expected: FAIL — `check_bidirectional` undefined.

- [ ] **Step 3: Write minimal implementation**

Add to `eval/validate.py`. Only links **between two existing zettels** are checked here (broken targets are Task 5's job); only relations in `RELATIONS` are reconciled (bad relations are Task 4/rule3's job):

```python
def check_bidirectional(k: Kasten) -> list:
    findings = []
    edges = {}  # (src_slug, dst_slug) -> list[LinkLine]
    for z in k.zettels.values():
        for link in z.links:
            edges.setdefault((z.slug, link.target), []).append(link)

    # self-links and duplicate same-direction lines
    for (src, dst), lines in edges.items():
        if src == dst:
            findings.append(Finding(
                'error', 'rule4', f'self-link [[{dst}]]',
                f'{src}.md:{lines[0].lineno}'))
            continue
        if len(lines) > 1:
            rels = ' + '.join(l.relation for l in lines)
            findings.append(Finding(
                'error', 'rule4',
                f'two link lines to [[{dst}]] ({rels}); one relationship per pair',
                f'{src}.md:{lines[0].lineno}'))

    # reconcile each unordered pair once
    seen = set()
    for (src, dst), lines in edges.items():
        if src == dst or dst not in k.zettels:
            continue
        pair = frozenset((src, dst))
        if pair in seen:
            continue
        seen.add(pair)
        fwd = edges.get((src, dst), [])
        rev = edges.get((dst, src), [])
        if not rev:
            findings.append(Finding(
                'error', 'rule4',
                f'link [[{src}]] -> [[{dst}]] not materialized at [[{dst}]]',
                f'{src}.md:{fwd[0].lineno}'))
            continue
        r_fwd = fwd[0].relation
        r_rev = rev[0].relation
        if r_fwd not in RELATIONS or r_rev not in RELATIONS:
            continue  # rule 3 already reports invalid relations
        if INVERSE[r_fwd] != r_rev:
            findings.append(Finding(
                'error', 'rule4',
                f'inverse mismatch: [[{src}]] "{r_fwd}" but [[{dst}]] says '
                f'"{r_rev}" (expected "{INVERSE[r_fwd]}")',
                f'{src}.md:{fwd[0].lineno}'))
    return findings
```

- [ ] **Step 4: Run test to verify it passes**

Run: `python3 -m pytest eval/tests/test_validate.py -k rule4 -v`
Expected: PASS (5 passed).

- [ ] **Step 5: Commit**

```bash
git add eval/validate.py eval/tests/test_validate.py
git commit -m "M2: rule 4 (bidirectional links: dup/missing-inverse/mismatch/self-link)"
```

---

## Task 7: Rule 5 — quotes outside literature notes (heuristic)

**Files:**
- Modify: `eval/validate.py`
- Test: `eval/tests/test_validate.py`

- [ ] **Step 1: Write the failing test**

Add to `eval/tests/test_validate.py`:

```python
def test_rule5_allows_agent_inference_aside(tmp_path):
    root = helpers.valid_kasten(tmp_path)
    aside = (
        'Attention retrieves values by query-key similarity rather than by position, '
        'a soft form of associative lookup.\n\n'
        '> agent inference: this generalizes beyond sequences.')
    bad = helpers.ZET_A.replace(
        'Attention retrieves values by query-key similarity rather than by position, '
        'a soft form of associative lookup.',
        aside)
    (root / 'kasten' / 'zettels' / 'attention-is-content-addressing.md').write_text(bad)
    assert validate.check_quotes(validate.load_kasten(root)) == []


def test_rule5_flags_bare_quote_in_zettel(tmp_path):
    root = helpers.valid_kasten(tmp_path)
    quoted = (
        'Attention retrieves values by query-key similarity rather than by position, '
        'a soft form of associative lookup.\n\n'
        '> "Attention is all you need."')
    bad = helpers.ZET_A.replace(
        'Attention retrieves values by query-key similarity rather than by position, '
        'a soft form of associative lookup.',
        quoted)
    (root / 'kasten' / 'zettels' / 'attention-is-content-addressing.md').write_text(bad)
    findings = validate.check_quotes(validate.load_kasten(root))
    assert any(f.rule == 'rule5' for f in findings)
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python3 -m pytest eval/tests/test_validate.py -k rule5 -v`
Expected: FAIL — `check_quotes` undefined.

- [ ] **Step 3: Write minimal implementation**

Add to `eval/validate.py` constants (near the regexes):

```python
# A reader/agent aside: '> <tag>: ...' where <tag> is lowercase words.
ASIDE_RE = re.compile(r'^>\s*[a-z][a-z ]*:')
```

Add the check:

```python
def check_quotes(k: Kasten) -> list:
    findings = []
    for z in k.zettels.values():
        for lineno, text in z.blockquotes:
            if not ASIDE_RE.match(text):
                findings.append(Finding(
                    'error', 'rule5',
                    'blockquote in zettel is not a "> <tag>:" aside '
                    '(possible quote — quotes belong only in literature notes)',
                    f'{z.path.name}:{lineno}'))
    return findings
```

- [ ] **Step 4: Run test to verify it passes**

Run: `python3 -m pytest eval/tests/test_validate.py -k rule5 -v`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add eval/validate.py eval/tests/test_validate.py
git commit -m "M2: rule 5 (quotes-outside-litnotes heuristic)"
```

---

## Task 8: Rule 6 — literature note anchors + block IDs

**Files:**
- Modify: `eval/validate.py`
- Test: `eval/tests/test_validate.py`

- [ ] **Step 1: Write the failing test**

Add to `eval/tests/test_validate.py`:

```python
def test_rule6_valid_litnote_passes(tmp_path):
    k = validate.load_kasten(helpers.valid_kasten(tmp_path))
    assert validate.check_litnotes(k) == []


def test_rule6_flags_source_note_missing_anchor(tmp_path):
    root = helpers.valid_kasten(tmp_path)
    bad = helpers.LIT_SRC.replace(
        '- Self-attention links all positions directly. (p.1, §1) ^src-01',
        '- Self-attention links all positions directly. ^src-01')
    (root / 'kasten' / 'literature' / 'src.md').write_text(bad)
    findings = validate.check_litnotes(validate.load_kasten(root))
    assert any(f.rule == 'rule6' and 'anchor' in f.message for f in findings)


def test_rule6_flags_source_note_missing_block_id(tmp_path):
    root = helpers.valid_kasten(tmp_path)
    bad = helpers.LIT_SRC.replace(
        '- Self-attention links all positions directly. (p.1, §1) ^src-01',
        '- Self-attention links all positions directly. (p.1, §1)')
    (root / 'kasten' / 'literature' / 'src.md').write_text(bad)
    findings = validate.check_litnotes(validate.load_kasten(root))
    assert any(f.rule == 'rule6' and 'block ID' in f.message for f in findings)


def test_rule6_flags_reader_note_missing_block_id(tmp_path):
    root = helpers.valid_kasten(tmp_path)
    bad = helpers.LIT_SRC.replace(
        '  > comment: feels like content addressing. ^src-03',
        '  > comment: feels like content addressing.')
    (root / 'kasten' / 'literature' / 'src.md').write_text(bad)
    findings = validate.check_litnotes(validate.load_kasten(root))
    assert any(f.rule == 'rule6' and 'block ID' in f.message for f in findings)
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python3 -m pytest eval/tests/test_validate.py -k rule6 -v`
Expected: FAIL — `check_litnotes` undefined.

- [ ] **Step 3: Write minimal implementation**

Add to `eval/validate.py` constants:

```python
ANCHOR_RE = re.compile(r'\(p\.\s*\d')
```

Add the check. A content line is classified after stripping whitespace and an optional leading `- ` bullet: a `>`-prefixed remainder is a reader aside (needs a block ID; anchor optional) unless it isn't an aside form, in which case it is a quote (treated as a source note: anchor + block ID); a plain bullet with text is a source note (anchor + block ID). Headings, blanks, and the intro paragraph are skipped.

```python
def check_litnotes(k: Kasten) -> list:
    findings = []
    for lit in k.litnotes.values():
        for lineno, raw in lit.lines:
            body = raw.strip()
            if not body or body.startswith('#') or body.startswith('---'):
                continue
            is_bullet = body.startswith('- ')
            remainder = body[2:].strip() if is_bullet else body
            has_id = bool(BLOCKID_RE.search(raw))
            has_anchor = bool(ANCHOR_RE.search(raw))

            if remainder.startswith('>'):
                if ASIDE_RE.match(remainder):          # reader note
                    if not has_id:
                        findings.append(Finding(
                            'error', 'rule6',
                            'reader note missing block ID',
                            f'{lit.path.name}:{lineno}'))
                else:                                  # quote == source note
                    if not has_anchor:
                        findings.append(Finding(
                            'error', 'rule6', 'quote missing page anchor',
                            f'{lit.path.name}:{lineno}'))
                    if not has_id:
                        findings.append(Finding(
                            'error', 'rule6', 'quote missing block ID',
                            f'{lit.path.name}:{lineno}'))
            elif is_bullet:                            # source note
                if not has_anchor:
                    findings.append(Finding(
                        'error', 'rule6', 'source note missing page anchor',
                        f'{lit.path.name}:{lineno}'))
                if not has_id:
                    findings.append(Finding(
                        'error', 'rule6', 'source note missing block ID',
                        f'{lit.path.name}:{lineno}'))
    return findings
```

- [ ] **Step 4: Run test to verify it passes**

Run: `python3 -m pytest eval/tests/test_validate.py -k rule6 -v`
Expected: PASS (4 passed).

- [ ] **Step 5: Commit**

```bash
git add eval/validate.py eval/tests/test_validate.py
git commit -m "M2: rule 6 (literature note anchors + block IDs)"
```

---

## Task 9: Rule 7 — structure notes have prompted-by

**Files:**
- Modify: `eval/validate.py`
- Test: `eval/tests/test_validate.py`

- [ ] **Step 1: Write the failing test**

Add to `eval/tests/test_validate.py`:

```python
STRUCT_OK = """---
type: structure
prompted-by: "brain/log/2026-06-18-1.md — cluster: attention"
created: 2026-06-18
---

# Attention cluster

A cluster about attention.

- [[attention-is-content-addressing]] — entry point.
- [[self-attention-connects-all-positions]] — the connectivity axis.
"""


def test_rule7_valid_structure_note_passes(tmp_path):
    root = helpers.valid_kasten(tmp_path)
    helpers.write_kasten(root, structures=[('attention-cluster', STRUCT_OK)])
    assert validate.check_structure(validate.load_kasten(root)) == []


def test_rule7_flags_missing_prompted_by(tmp_path):
    root = helpers.valid_kasten(tmp_path)
    bad = '\n'.join(ln for ln in STRUCT_OK.splitlines()
                    if not ln.startswith('prompted-by:')) + '\n'
    helpers.write_kasten(root, structures=[('attention-cluster', bad)])
    findings = validate.check_structure(validate.load_kasten(root))
    assert any(f.rule == 'rule7' for f in findings)
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python3 -m pytest eval/tests/test_validate.py -k rule7 -v`
Expected: FAIL — `check_structure` undefined.

- [ ] **Step 3: Write minimal implementation**

Add to `eval/validate.py`:

```python
def check_structure(k: Kasten) -> list:
    findings = []
    for s in k.structures.values():
        if not s.fm.get('prompted-by', '').strip():
            findings.append(Finding(
                'error', 'rule7',
                'structure note missing prompted-by:',
                f'{s.path.name}'))
    return findings
```

- [ ] **Step 4: Run test to verify it passes**

Run: `python3 -m pytest eval/tests/test_validate.py -k rule7 -v`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add eval/validate.py eval/tests/test_validate.py
git commit -m "M2: rule 7 (structure notes require prompted-by)"
```

---

## Task 10: Rule 9 — brain core line cap

**Files:**
- Modify: `eval/validate.py`
- Test: `eval/tests/test_validate.py`

- [ ] **Step 1: Write the failing test**

Add to `eval/tests/test_validate.py`:

```python
def test_rule9_no_brain_is_fine(tmp_path):
    k = validate.load_kasten(helpers.valid_kasten(tmp_path))
    assert k.brain_core is None
    assert validate.check_brain(k) == []


def test_rule9_brain_core_within_cap_passes(tmp_path):
    root = helpers.valid_kasten(tmp_path)
    helpers.write_kasten(root, brain_core='\n'.join(f'line {i}' for i in range(50)))
    assert validate.check_brain(validate.load_kasten(root)) == []


def test_rule9_flags_oversized_brain_core(tmp_path):
    root = helpers.valid_kasten(tmp_path)
    helpers.write_kasten(root, brain_core='\n'.join(f'line {i}' for i in range(101)))
    findings = validate.check_brain(validate.load_kasten(root))
    assert any(f.rule == 'rule9' for f in findings)
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python3 -m pytest eval/tests/test_validate.py -k rule9 -v`
Expected: FAIL — `check_brain` undefined.

- [ ] **Step 3: Write minimal implementation**

Add to `eval/validate.py`:

```python
BRAIN_CORE_CAP = 100


def check_brain(k: Kasten) -> list:
    findings = []
    if k.brain_core is not None:
        n = len(k.brain_core.read_text().splitlines())
        if n > BRAIN_CORE_CAP:
            findings.append(Finding(
                'error', 'rule9',
                f'brain/core.md is {n} lines (cap {BRAIN_CORE_CAP})',
                'brain/core.md'))
    return findings
```

- [ ] **Step 4: Run test to verify it passes**

Run: `python3 -m pytest eval/tests/test_validate.py -k rule9 -v`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add eval/validate.py eval/tests/test_validate.py
git commit -m "M2: rule 9 (brain/core.md line cap)"
```

---

## Task 11: Health signals

**Files:**
- Modify: `eval/validate.py`
- Test: `eval/tests/test_validate.py`

- [ ] **Step 1: Write the failing test**

Add to `eval/tests/test_validate.py`:

```python
def test_link_density_computes_mean_median(tmp_path):
    k = validate.load_kasten(helpers.valid_kasten(tmp_path))
    stats = validate.link_density(k)
    # two zettels, one link line each
    assert stats['mean'] == 1.0
    assert stats['median'] == 1.0
    assert stats['min'] == 1
    assert stats['max'] == 1


def test_relation_counts(tmp_path):
    k = validate.load_kasten(helpers.valid_kasten(tmp_path))
    counts = validate.relation_counts(k)
    assert counts['generalizes'] == 1
    assert counts['exemplifies'] == 1


def test_health_reports_sourceless_zettel_as_flag(tmp_path):
    root = helpers.valid_kasten(tmp_path)
    out = []
    skip = False
    for ln in helpers.ZET_A.splitlines():
        if ln.strip() == '## Sources':
            skip = True
        if not skip:
            out.append(ln)
    (root / 'kasten' / 'zettels' / 'attention-is-content-addressing.md').write_text('\n'.join(out) + '\n')
    findings = validate.check_health(validate.load_kasten(root))
    assert all(f.severity == 'flag' for f in findings)
    assert any(f.rule == 'health:sourceless' and
               'attention-is-content-addressing' in f.message for f in findings)


def test_health_flags_monoculture(tmp_path):
    root = tmp_path / 'mono'
    # two pairs, all extends/extended-by -> 100% extends share
    za = """---
type: zettel
concepts: [attention]
created: 2026-06-18
kind: distilled
---

# A claim

Body text for claim a.

## Links

- extends [[b-claim]] — continues b along the same line.

## Sources

- [[src#^src-01]]
"""
    zb = """---
type: zettel
concepts: [attention]
created: 2026-06-18
kind: distilled
---

# B claim

Body text for claim b.

## Links

- extended-by [[a-claim]] — a continues this.

## Sources

- [[src#^src-02]]
"""
    helpers.write_kasten(root, zettels=[('a-claim', za), ('b-claim', zb)],
                         litnotes=[('src', helpers.LIT_SRC)], concepts=helpers.CONCEPTS)
    findings = validate.check_health(validate.load_kasten(root))
    assert any(f.rule == 'health:monoculture' for f in findings)


def test_health_near_duplicate_candidates(tmp_path):
    root = tmp_path / 'dup'
    base = """---
type: zettel
concepts: [attention, path-length]
created: 2026-06-18
kind: distilled
---

# {title}

{body}

## Sources

- [[src#^src-01]]
"""
    helpers.write_kasten(
        root,
        zettels=[('claim-one', base.format(title='Claim one', body='Body one.')),
                 ('claim-two', base.format(title='Claim two', body='Body two.'))],
        litnotes=[('src', helpers.LIT_SRC)], concepts=helpers.CONCEPTS)
    findings = validate.check_health(validate.load_kasten(root))
    assert any(f.rule == 'health:near-duplicate' for f in findings)
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python3 -m pytest eval/tests/test_validate.py -k "density or relation_counts or health" -v`
Expected: FAIL — `link_density` / `relation_counts` / `check_health` undefined.

- [ ] **Step 3: Write minimal implementation**

Add to `eval/validate.py`. Pure helpers first, then the flag-producing `check_health`:

```python
# ---------------------------------------------------------------- health

EXTENDS_SHARE_MAX = 0.5     # links.md §5 monoculture alarm
DISTILLED_SHARE_MAX = 0.6   # zettels.md shallow-kasten warning
NEAR_DUP_SHARED_TAGS = 2    # concept-overlap dedup candidate threshold


def link_density(k: Kasten) -> dict:
    degrees = [len(z.links) for z in k.zettels.values()]
    if not degrees:
        return {'mean': 0.0, 'median': 0.0, 'min': 0, 'max': 0}
    return {
        'mean': round(statistics.mean(degrees), 2),
        'median': statistics.median(degrees),
        'min': min(degrees),
        'max': max(degrees),
    }


def relation_counts(k: Kasten) -> Counter:
    c = Counter()
    for z in k.zettels.values():
        for link in z.links:
            if link.relation in RELATIONS:
                c[link.relation] += 1
    return c


def check_health(k: Kasten) -> list:
    findings = []
    zettels = list(k.zettels.values())
    total_z = len(zettels)

    # sourceless zettels (former rule 1)
    sourceless = [z.slug for z in zettels if not z.has_sources_section or not z.sources]
    findings.append(Finding(
        'flag', 'health:sourceless',
        f'sourceless zettels: {len(sourceless)}'
        + (f' ({", ".join(sourceless)})' if sourceless else '')))

    # relation distribution + monoculture alarm
    counts = relation_counts(k)
    total_links = sum(counts.values())
    dist = ', '.join(f'{r} {n}' for r, n in counts.most_common()) or 'none'
    findings.append(Finding('flag', 'health:relations', f'relation distribution: {dist}'))
    if total_links:
        ext = counts['extends'] + counts['extended-by']
        if ext / total_links > EXTENDS_SHARE_MAX:
            findings.append(Finding(
                'flag', 'health:monoculture',
                f'extends share {ext}/{total_links} '
                f'({ext / total_links:.0%}) exceeds {EXTENDS_SHARE_MAX:.0%}'))

    # hierarchy present
    hier = counts['exemplifies'] + counts['generalizes']
    if hier == 0:
        findings.append(Finding('flag', 'health:flat',
                                'no exemplifies/generalizes links (flat kasten)'))

    # tension present
    tension_links = counts['qualifies'] + counts['qualified-by'] + counts['contradicts']
    tension_kinds = sum(1 for z in zettels
                        if z.kinds and z.kinds[0] in ('tension', 'open-question'))
    if tension_links + tension_kinds == 0:
        findings.append(Finding('flag', 'health:no-tension',
                                'no qualifies/contradicts links or tension zettels'))

    # parallels rate
    if total_links:
        findings.append(Finding(
            'flag', 'health:parallels',
            f'parallels rate: {counts["parallels"]}/{total_links} '
            f'({counts["parallels"] / total_links:.0%})'))

    # kind distribution + distilled-dominant
    kind_counts = Counter(z.kinds[0] for z in zettels if z.kinds)
    kdist = ', '.join(f'{kd} {n}' for kd, n in kind_counts.most_common()) or 'none'
    findings.append(Finding('flag', 'health:kinds', f'kind distribution: {kdist}'))
    if total_z and kind_counts['distilled'] / total_z > DISTILLED_SHARE_MAX:
        findings.append(Finding(
            'flag', 'health:shallow',
            f'distilled share {kind_counts["distilled"]}/{total_z} '
            f'({kind_counts["distilled"] / total_z:.0%}) — shallow-kasten warning'))

    # concept-tag near-duplicate candidates
    slugs = sorted(k.zettels)
    for i in range(len(slugs)):
        for j in range(i + 1, len(slugs)):
            a, b = k.zettels[slugs[i]], k.zettels[slugs[j]]
            shared = set(a.concepts) & set(b.concepts)
            if len(shared) >= NEAR_DUP_SHARED_TAGS:
                findings.append(Finding(
                    'flag', 'health:near-duplicate',
                    f'[[{a.slug}]] & [[{b.slug}]] share tags {sorted(shared)}'))

    # link density
    d = link_density(k)
    findings.append(Finding(
        'flag', 'health:link-density',
        f'link density: mean {d["mean"]}, median {d["median"]}, '
        f'min {d["min"]}, max {d["max"]}'))

    # orphans
    orphans = [z.slug for z in zettels if not z.links]
    findings.append(Finding(
        'flag', 'health:orphans',
        f'orphans: {len(orphans)}' + (f' ({", ".join(orphans)})' if orphans else '')))

    # counts
    findings.append(Finding(
        'flag', 'health:counts',
        f'counts: {total_z} zettels, {len(k.litnotes)} literature notes, '
        f'{len(k.structures)} structure notes, {total_links} links, '
        f'{len(k.concepts)} concepts'))

    return findings
```

- [ ] **Step 4: Run test to verify it passes**

Run: `python3 -m pytest eval/tests/test_validate.py -k "density or relation_counts or health" -v`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add eval/validate.py eval/tests/test_validate.py
git commit -m "M2: health signals (incl. link density, monoculture, near-dup)"
```

---

## Task 12: Aggregation, report, CLI

**Files:**
- Modify: `eval/validate.py`
- Test: `eval/tests/test_validate.py`

- [ ] **Step 1: Write the failing test**

Add to `eval/tests/test_validate.py`:

```python
def test_run_valid_kasten_has_no_errors(tmp_path):
    k = validate.load_kasten(helpers.valid_kasten(tmp_path))
    findings = validate.run(k)
    assert [f for f in findings if f.severity == 'error'] == []
    assert validate.exit_code(findings) == 0


def test_run_collects_errors_from_multiple_rules(tmp_path):
    root = helpers.valid_kasten(tmp_path)
    bad = helpers.ZET_A.replace('concepts: [attention]', 'concepts: [nope]')
    bad = bad.replace('[[self-attention-connects-all-positions]]', '[[ghost]]')
    (root / 'kasten' / 'zettels' / 'attention-is-content-addressing.md').write_text(bad)
    findings = validate.run(validate.load_kasten(root))
    rules = {f.rule for f in findings if f.severity == 'error'}
    assert 'rule2' in rules
    assert 'integrity' in rules
    assert validate.exit_code(findings) == 1


def test_format_report_groups_sections(tmp_path):
    k = validate.load_kasten(helpers.valid_kasten(tmp_path))
    report = validate.format_report(validate.run(k))
    assert '=== Validity ===' in report
    assert '=== Graph integrity ===' in report
    assert '=== Health signals ===' in report
    assert 'SUMMARY' in report
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python3 -m pytest eval/tests/test_validate.py -k "run_ or format_report" -v`
Expected: FAIL — `run` / `exit_code` / `format_report` undefined.

- [ ] **Step 3: Write minimal implementation**

Add to `eval/validate.py`:

```python
# ---------------------------------------------------------------- aggregation

VALIDITY_RULES = ['rule2', 'rule3', 'rule4', 'rule5', 'rule6', 'rule7', 'rule9']


def run(k: Kasten) -> list:
    findings = []
    findings += check_concepts(k)
    findings += check_link_lines(k)
    findings += check_bidirectional(k)
    findings += check_integrity(k)
    findings += check_quotes(k)
    findings += check_litnotes(k)
    findings += check_structure(k)
    findings += check_brain(k)
    findings += check_health(k)
    return findings


def exit_code(findings: list) -> int:
    return 1 if any(f.severity == 'error' for f in findings) else 0


def format_report(findings: list) -> str:
    errors = [f for f in findings if f.severity == 'error']
    flags = [f for f in findings if f.severity == 'flag']
    lines = []

    def emit(title, rules):
        lines.append(f'=== {title} ===')
        section_errs = [f for f in errors if f.rule in rules]
        if not section_errs:
            lines.append('[OK] no violations')
        else:
            for f in section_errs:
                loc = f' ({f.location})' if f.location else ''
                lines.append(f'[FAIL] {f.rule}: {f.message}{loc}')

    emit('Validity', set(VALIDITY_RULES))
    emit('Graph integrity', {'integrity'})

    lines.append('=== Health signals ===')
    for f in flags:
        lines.append(f'[flag] {f.message}')
    lines.append('(self-containment and brain world-claim purity are inspection-only — Decision #12)')

    n_err = len(errors)
    verdict = 'FAIL' if n_err else 'PASS'
    rules_hit = len({f.rule for f in errors})
    lines.append('')
    lines.append(f'SUMMARY: {n_err} violations across {rules_hit} rule(s) → '
                 f'{verdict} (exit {exit_code(findings)})')
    return '\n'.join(lines)


def main(argv=None) -> int:
    argv = argv if argv is not None else sys.argv[1:]
    if len(argv) != 1:
        print('usage: python3 eval/validate.py <run-dir>', file=sys.stderr)
        return 2
    k = load_kasten(argv[0])
    findings = run(k)
    print(format_report(findings))
    return exit_code(findings)


if __name__ == '__main__':
    sys.exit(main())
```

- [ ] **Step 4: Run test to verify it passes**

Run: `python3 -m pytest eval/tests/test_validate.py -v`
Expected: PASS (whole suite).

- [ ] **Step 5: Commit**

```bash
git add eval/validate.py eval/tests/test_validate.py
git commit -m "M2: aggregation, grouped report, CLI + exit code"
```

---

## Task 13: Integration tests against the m2-stress runs

**Files:**
- Test: `eval/tests/test_validate.py`

- [ ] **Step 1: Write the failing test**

Add to `eval/tests/test_validate.py`:

```python
import pathlib

REPO = pathlib.Path(__file__).resolve().parents[2]


def test_integration_prev08_run_surfaces_rule4_bugs():
    run_dir = REPO / 'docs' / 'm2-stress' / 'attention'
    k = validate.load_kasten(run_dir)
    findings = validate.run(k)
    rule4 = [f for f in findings if f.rule == 'rule4']
    # the pre-v0.8 fixture is known to carry dup-relation + inverse-mismatch bugs
    assert rule4, 'expected rule4 violations in the known-buggy pre-v0.8 run'
    assert validate.exit_code(findings) == 1


def test_integration_v08_run_parses_and_reports():
    run_dir = REPO / 'docs' / 'm2-stress' / 'attention-v0.8'
    k = validate.load_kasten(run_dir)
    findings = validate.run(k)               # must not raise
    report = validate.format_report(findings)
    assert 'SUMMARY' in report
```

- [ ] **Step 2: Run test to verify it fails or surfaces real state**

Run: `python3 -m pytest eval/tests/test_validate.py -k integration -v`
Expected: `test_integration_prev08_run_surfaces_rule4_bugs` PASSES (the script catches the known bugs). If it FAILS, that is a real finding about the checker — debug `check_bidirectional` against the actual files before proceeding (use `superpowers:systematic-debugging`).

- [ ] **Step 3: Inspect the real reports (no code change)**

Run: `python3 eval/validate.py docs/m2-stress/attention` then `python3 eval/validate.py docs/m2-stress/attention-v0.8`
Expected: grouped reports. Confirm the pre-v0.8 run lists ~4 dup-relation + ~6 inverse-mismatch rule4 violations (ROADMAP 2026-06-18). Record anything surprising for the session log (Task 14).

- [ ] **Step 4: Run the whole suite**

Run: `python3 -m pytest eval/tests/ -v`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add eval/tests/test_validate.py
git commit -m "M2: integration tests vs m2-stress attention runs"
```

---

## Task 14: Spec amendment (rule 1 → health signal) + ROADMAP

**Files:**
- Modify: `docs/spec/layout.md`
- Modify: `docs/zettelkasten-knowledge-agent-design.md`
- Modify: `CLAUDE.md`
- Modify: `ROADMAP.md`

This task carries no automated test; verification is that the docs read consistently and the script's behavior (rule 1 is a health signal) matches them.

- [ ] **Step 1: Amend `docs/spec/layout.md`**

Replace validity-checklist rule 1:

> `1. Every zettel has ≥1 ## Sources block-reference into a literature note (provenance chain).`

with:

```markdown
1. Every **corpus-derived** zettel has ≥1 `## Sources` block-reference into a literature note
   (the provenance chain). A zettel may legitimately have *no* source — one born at task time
   from synthesis or a eureka (design doc §5.4) — so missing Sources is **not** a hard error but
   a reported health signal ("sourceless zettels"). A Sources block that *is* present must
   resolve (every block-ref points to a real literature block — a graph-integrity error if not).
```

Then update the closing sentence:

> `Rules 1–7 and 9 are mechanically checkable and form the basis of the validity / health script (ROADMAP M2). Rule 8 is judged by inspection (no automated scoring — Decision #12).`

to:

```markdown
Rules 2–7 and 9, plus graph integrity, are the hard gate of the **validity / health script**
(ROADMAP M2; spec [validity-script.md](validity-script.md)). Rule 1 is reported as a health
signal (sourceless-zettel count), not gated. Rule 8 (self-containment) is judged by inspection
(no automated scoring — Decision #12).
```

- [ ] **Step 2: Amend `docs/zettelkasten-knowledge-agent-design.md` §5.1**

Find the provenance bullet:

> `- **Provenance.** Every zettel traces to literature notes, which trace to a document span — the structural defense against hallucinated content.`

Replace with:

```markdown
- **Provenance.** Every *corpus-derived* zettel traces to literature notes, which trace to a
  document span — the structural defense against hallucinated content. Task-time zettels (born
  from synthesis or eureka during work, §5.4) are the sanctioned exception: they cite the brain
  material they came from, or nothing, and are surfaced by the validity script as "sourceless"
  for review rather than rejected. *(Refined 2026-06-18, Decision #15.)*
```

- [ ] **Step 3: Amend `CLAUDE.md` two-pass invariant**

Find, in the "Two-pass ingestion" invariant:

> `Every zettel must still trace to a literature-note block which traces to a document span (provenance unchanged). (Decision #14.)`

Replace with:

```markdown
Every *corpus-derived* zettel must still trace to a literature-note block which traces to a
document span; task-time zettels (synthesis/eureka via the brain inbox, design doc §5.4) are the
exception and are surfaced as "sourceless" by the validity script rather than required to cite a
span. (Decisions #14, #15.)
```

- [ ] **Step 4: Add Decision #15, session log, and check the M2 box in `ROADMAP.md`**

Add to the Decisions table:

```markdown
| 15 | **Rule 1 (every zettel cites a literature span) relaxed from hard requirement to a health signal.** Task-time/eureka zettels (design doc §5.4) legitimately have no corpus source, so the validity script reports a "sourceless zettels" count instead of failing; a Sources block that *is* present must still resolve (graph-integrity error). Amends spec/layout.md rule 1, design doc §5.1, CLAUDE.md two-pass invariant. Per user direction while specifying the validity script. | spec/validity-script.md §8; spec/layout.md; design doc §5.1; CLAUDE.md | 2026-06-18 |
```

Check the validity-script box under M2:

```markdown
- ✅ **Validity / measurement script** (deterministic, **NO LLM-as-judge** — Decision #12), run after each test ingest:
```

Append a session-log entry:

```markdown
- **2026-06-18 (M2 — validity/health script)** — Built `eval/validate.py` (Python stdlib only;
  spec `docs/spec/validity-script.md`). Hard gate: rules 2–7,9 + graph integrity (broken
  wikilinks, dangling block-refs, bidirectional inverse/one-per-pair). Health signals: sourceless
  zettels (relaxed rule 1, Decision #15), relation/kind distribution, monoculture/flat/no-tension
  alarms, parallels rate, near-duplicate candidates, **link density** (mean/median/min/max),
  orphans, counts. TDD with synthetic fixtures + integration tests against the two m2-stress runs;
  confirmed the script surfaces the known pre-v0.8 link bugs. **Next:** fresh full cold ingest of
  a not-yet-used/large corpus doc against spec v0.8, running the script on the output.
```

- [ ] **Step 5: Update the Status block in `ROADMAP.md`**

Update the `**Current milestone:**` / `**Last session:**` lines at the top to reflect that the validity script is done and the remaining M2 work is the fresh-doc stress ingest. Keep it to the existing two-line format.

- [ ] **Step 6: Verify the full suite still passes, then commit**

Run: `python3 -m pytest eval/tests/ -v`
Expected: PASS.

```bash
git add docs/spec/layout.md docs/zettelkasten-knowledge-agent-design.md CLAUDE.md ROADMAP.md
git commit -m "M2: relax rule 1 to health signal (Decision #15) + ROADMAP update"
```

---

## Self-review notes

- **Spec coverage:** §1 invocation/scope → Task 12 (`main`). §2 parsing → Tasks 1–2. §3 rules 2,3,5,6,7,9 → Tasks 3,4,7,8,9,10. §4 graph integrity + rule 4 → Tasks 5,6. §5 health signals incl. sourceless + link density → Task 11. §6 relation/inverse map → Task 4 (constants). §7 output/exit → Task 12. §8 spec amendment → Task 14. §9 testing (synthetic + integration) → every task + Task 13.
- **No placeholders:** every code step is complete; every command has expected output.
- **Type consistency:** `Finding(severity, rule, message, location)`, `Kasten`, `Zettel`, `LinkLine`, `SourceRef`, `LitNote`, `StructureNote`, and the `check_*(k) -> list` / `link_density(k) -> dict` / `relation_counts(k) -> Counter` signatures are used identically across tasks.
- **Known design accept:** rule 5 is heuristic (documented in spec §3); rule 6 treats a non-aside blockquote in a litnote as a quote requiring anchor+ID.
