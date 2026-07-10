from lark.tree import Meta, Tree


class TransientMetaTree(Tree):
    discard_explicit_meta = True


def test_transient_tree_discards_explicit_metadata():
    meta = Meta()
    meta.line = 4

    tree = TransientMetaTree('start', [], meta=meta)

    assert tree.meta.empty
