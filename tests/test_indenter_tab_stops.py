from lark import Lark
from lark.indenter import Indenter


class TabStopIndenter(Indenter):
    NL_type = '_NL'
    OPEN_PAREN_types = []
    CLOSE_PAREN_types = []
    INDENT_type = '_INDENT'
    DEDENT_type = '_DEDENT'
    tab_len = 8


def test_tabs_advance_to_the_next_tab_stop():
    parser = Lark(r'''
        start: "root" _NL _INDENT "first" _NL "second" _NL _DEDENT
        _NL: /(\r?\n[\t ]*)+/
        %declare _INDENT _DEDENT
    ''', parser='lalr', postlex=TabStopIndenter())

    parser.parse("root\n   \t \tfirst\n    \t\tsecond\n")
