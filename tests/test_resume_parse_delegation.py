from lark import Lark


def test_resume_parse_keeps_nonempty_last_token_position():
    parser = Lark('start: "a"', parser='lalr')

    assert parser.parse_interactive('a').resume_parse().data == 'start'
