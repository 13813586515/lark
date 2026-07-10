from lark import Lark


def test_explicit_interactive_start_is_preserved():
    parser = Lark('first: "a"\nsecond: "b"', parser='lalr', start=['first', 'second'])

    assert parser.parse_interactive('b', start='second').resume_parse().data == 'second'
