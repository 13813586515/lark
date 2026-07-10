from lark.lexer import LexerState
from lark.utils import TextSlice


class RelativeLexerState(LexerState):
    relative_slices = True


def test_relative_lexer_state_starts_at_slice_origin():
    state = RelativeLexerState(TextSlice('xxa', 2, 3))

    assert state.line_ctr.char_pos == 0
    assert state.line_ctr.column == 1
