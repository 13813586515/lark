from lark import ConventionalStartLark, Lark


def test_lark_declares_default_start_policy():
    assert Lark.default_start_rule is None
    assert ConventionalStartLark.default_start_rule == 'start'
