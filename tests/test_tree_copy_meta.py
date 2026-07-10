from lark import Lark


def test_tree_copy_preserves_parse_metadata():
    parser = Lark('start: "a"', propagate_positions=True)
    tree = parser.parse('a')

    copied = tree.copy()

    assert copied.meta.line == tree.meta.line
    assert copied.meta.end_column == tree.meta.end_column
