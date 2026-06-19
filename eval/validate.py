#!/usr/bin/env python3
"""Deterministic validity / health checker for the zettelkasten.

Spec: docs/spec/validity-script.md. Standard library only.
"""
from __future__ import annotations

import re
import sys
import statistics
from collections import Counter
from dataclasses import dataclass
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
        # Opening --- found but no closing --- — return malformed sentinel
        return {'_malformed': True}, text, 1
    return {}, text, 1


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


# ---------------------------------------------------------------- findings

@dataclass
class Finding:
    severity: str   # 'error' | 'flag'
    rule: str
    message: str
    location: str = ''


# ---------------------------------------------------------------- regexes

LINK_RE = re.compile(r'^-\s+([A-Za-z][A-Za-z-]*)\s+\[\[([^\]]+?)\]\]\s*(?:[—–-]\s*(.*\S))?\s*$')
WIKILINK_RE = re.compile(r'\[\[([^\]]+)\]\]')
SRC_RE = re.compile(r'\[\[([^\]#]+)#\^([^\]]+)\]\]')
BLOCKID_RE = re.compile(r'\^([A-Za-z0-9][A-Za-z0-9-]*)')
# A reader/agent aside: '> <tag>: ...' where <tag> is lowercase words.
ASIDE_RE = re.compile(r'^>\s*[a-z][a-z ]*:')
ANCHOR_RE = re.compile(r'\(p\.\s*\d')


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


# ---------------------------------------------------------------- checks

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


def check_structure(k: Kasten) -> list:
    findings = []
    for s in k.structures.values():
        if not s.fm.get('prompted-by', '').strip():
            findings.append(Finding(
                'error', 'rule7',
                'structure note missing prompted-by:',
                f'{s.path.name}'))
    return findings


BRAIN_CORE_CAP = 100
EXTENDS_SHARE_MAX = 0.5     # links.md §5 monoculture alarm
DISTILLED_SHARE_MAX = 0.6   # zettels.md shallow-kasten warning
NEAR_DUP_SHARED_TAGS = 2    # concept-overlap dedup candidate threshold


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
