from lark import Lark


def test_standard_lark_keeps_ignore_defaults():
    parser = Lark('start: WORD WORD\nWORD: /[a-z]+/\n%ignore " "', parser=None, lexer='basic')
    assert [token.value for token in parser.lex('left right')] == ['left', 'right']
