from lark import Lark, UnfilteredLark


def test_lark_declares_default_lex_policy():
    assert Lark.default_lex_dont_ignore is False
    assert UnfilteredLark.default_lex_dont_ignore is True
