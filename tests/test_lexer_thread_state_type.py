from lark import Lark
from lark.lexer import LexerState, LexerThread


class CustomState(LexerState):
    pass


class CustomThread(LexerThread):
    LexerState = CustomState


def test_custom_lexer_thread_selects_state_type():
    parser = Lark('start: "a"', parser='lalr', _plugins={'LexerThread': CustomThread})
    interactive = parser.parse_interactive('a')

    assert isinstance(interactive.lexer_thread.state, CustomState)
