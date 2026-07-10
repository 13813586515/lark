from lark.reconstruct import CompactReconstructor


def test_compact_reconstructor_declares_spacing_policy():
    assert CompactReconstructor.default_insert_spaces is False
