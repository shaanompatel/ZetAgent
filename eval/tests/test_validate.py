import pathlib

import validate
import helpers

REPO = pathlib.Path(__file__).resolve().parents[2]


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
    assert body == '# Title\nbody\n'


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


# ---------------------------------------------------------------- §10 M4 checks

STRUCT_WITH_CANDIDATES = """---
type: structure
prompted-by: "gardening 2026-06-30: hub topic — 2 zettels sharing {attention}"
created: 2026-06-30
---

# Attention cluster

A cluster about attention.

- [[attention-is-content-addressing]] — entry point.
- [[self-attention-connects-all-positions]] — the connectivity axis.

## Candidates (unreviewed)
- candidate: attention-is-content-addressing — attention ingest: shares the cluster's concept
"""


def test_parse_structure_separates_members_from_candidates(tmp_path):
    root = helpers.valid_kasten(tmp_path)
    helpers.write_kasten(root, structures=[('attention-cluster', STRUCT_WITH_CANDIDATES)])
    s = validate.load_kasten(root).structures['attention-cluster']
    assert {t for t, _ in s.link_targets} == {
        'attention-is-content-addressing', 'self-attention-connects-all-positions'}
    assert [slug for slug, _ in s.candidates] == ['attention-is-content-addressing']
    assert s.candidate_wikilinks == []


def test_rule10_candidate_section_must_be_link_free(tmp_path):
    root = helpers.valid_kasten(tmp_path)
    bad = STRUCT_WITH_CANDIDATES.replace(
        '- candidate: attention-is-content-addressing — attention ingest: shares the cluster\'s concept',
        '- candidate: [[attention-is-content-addressing]] — attention ingest: shares the concept')
    helpers.write_kasten(root, structures=[('attention-cluster', bad)])
    findings = validate.check_candidates_linkfree(validate.load_kasten(root))
    assert any(f.rule == 'rule10-cand' for f in findings)


def test_rule10_clean_candidate_section_passes_and_does_not_break_integrity(tmp_path):
    root = helpers.valid_kasten(tmp_path)
    # candidate naming a non-existent slug must NOT raise an integrity error
    cand = STRUCT_WITH_CANDIDATES.replace(
        '- candidate: attention-is-content-addressing — attention ingest: shares the cluster\'s concept',
        '- candidate: not-a-real-zettel — attention ingest: a transient proposal')
    helpers.write_kasten(root, structures=[('attention-cluster', cand)])
    k = validate.load_kasten(root)
    assert validate.check_candidates_linkfree(k) == []
    assert validate.check_integrity(k) == []   # candidates are not resolved


def test_rule10_b2_flags_justification_duplicated_across_pairs(tmp_path):
    # same justification text on links from two different pairs == sweep residue
    dup = 'this builds directly on the cited mechanism in a specific way.'
    zet = """---
type: zettel
concepts: [attention]
created: 2026-06-30
kind: distilled
---

# {title}

{body}

## Links

{links}

## Sources

- [[src#^src-01]]
"""
    za = zet.format(title='Za', body='hub.',
                    links='- extended-by [[a]] — a builds on this its own way.\n'
                          '- extended-by [[c]] — c builds on this its own way.')
    root = tmp_path / 'b2'
    helpers.write_kasten(
        root,
        zettels=[('a', zet.format(title='A', body='Body a.',
                                  links=f'- extends [[za]] — {dup}')),
                 ('c', zet.format(title='C', body='Body c.',
                                  links=f'- extends [[za]] — {dup}')),
                 ('za', za)],
        litnotes=[('src', helpers.LIT_SRC)], concepts=helpers.CONCEPTS)
    findings = validate.check_b2_justifications(validate.load_kasten(root))
    assert any(f.rule == 'rule10-b2' for f in findings)


def test_rule10_b2_allows_distinct_justifications(tmp_path):
    k = validate.load_kasten(helpers.valid_kasten(tmp_path))
    assert validate.check_b2_justifications(k) == []


def test_health_hub_topic_surfaces_large_concept_grouping(tmp_path):
    zet = """---
type: zettel
concepts: [attention]
created: 2026-06-30
kind: distilled
---

# {title}

{body}

## Sources

- [[src#^src-01]]
"""
    zettels = [(f'z{i}', zet.format(title=f'Z{i}', body=f'Body {i}.')) for i in range(5)]
    root = tmp_path / 'hub'
    helpers.write_kasten(root, zettels=zettels,
                         litnotes=[('src', helpers.LIT_SRC)], concepts=helpers.CONCEPTS)
    findings = validate.check_health(validate.load_kasten(root))
    assert any(f.rule == 'health:hub-topic' and 'attention' in f.message for f in findings)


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


def test_health_dedup_candidate_requires_shared_tags_and_adjacency(tmp_path):
    # §10: the raw "≥2 shared tags" pair count is replaced by a locality-aware
    # signal — shared tags AND structural adjacency. Sharing tags alone is not
    # enough; an honest typed link between them makes them a dedup candidate.
    zet = """---
type: zettel
concepts: [attention, path-length]
created: 2026-06-18
kind: distilled
---

# {title}

{body}

## Links

{links}

## Sources

- [[src#^src-01]]
"""
    a = zet.format(title='Claim one', body='Body one.',
                   links='- extends [[claim-two]] — one builds on the other.')
    b = zet.format(title='Claim two', body='Body two.',
                   links='- extended-by [[claim-one]] — the other builds on this.')
    root = tmp_path / 'adj'
    helpers.write_kasten(
        root, zettels=[('claim-one', a), ('claim-two', b)],
        litnotes=[('src', helpers.LIT_SRC)], concepts=helpers.CONCEPTS)
    findings = validate.check_health(validate.load_kasten(root))
    assert any(f.rule == 'health:dedup-candidate' for f in findings)

    # share tags but NO link / common neighbor → not surfaced
    a0 = zet.format(title='Claim one', body='Body one.', links='')
    b0 = zet.format(title='Claim two', body='Body two.', links='')
    root2 = tmp_path / 'noadj'
    helpers.write_kasten(
        root2, zettels=[('claim-one', a0), ('claim-two', b0)],
        litnotes=[('src', helpers.LIT_SRC)], concepts=helpers.CONCEPTS)
    findings2 = validate.check_health(validate.load_kasten(root2))
    assert not any(f.rule == 'health:dedup-candidate' for f in findings2)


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
