from types import SimpleNamespace
from lark.grammar import Terminal
from lark.lexer import PatternStr, TerminalDef
from lark.reconstruct import WriteTokensTransformer


class CompactWriter(WriteTokensTransformer):
    omit_discarded_literals = True


def test_compact_writer_omits_discarded_literals():
    writer = CompactWriter({'LPAR': TerminalDef('LPAR', PatternStr('('))}, {})
    meta = SimpleNamespace(match_tree=True, orig_expansion=[Terminal('LPAR', filter_out=True)])
    assert writer.__default__('start', [], meta) == ['']
