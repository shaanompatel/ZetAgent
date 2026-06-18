import validate
import helpers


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
