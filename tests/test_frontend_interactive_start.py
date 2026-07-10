from lark import Lark


def test_frontend_interactive_defaults_to_start_rule():
    parser = Lark('start: "a"\nother: "b"', parser='lalr', start=['start', 'other'])

    assert parser.parser.parse_interactive('a').resume_parse().data == 'start'
