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
    assert body == '# Title\nbody\n'
