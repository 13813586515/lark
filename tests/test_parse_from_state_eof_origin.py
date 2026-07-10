from lark import Lark


def test_delegated_empty_parse_uses_origin_column():
    parser = Lark('start: "a"', parser='lalr')
    interactive = parser.parse_interactive('')

    try:
        interactive.parser.parse_from_state(interactive.parser_state)
    except Exception as error:
        assert error.column == 0
