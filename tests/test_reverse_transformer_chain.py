from lark import Transformer, Tree
from lark.visitors import TransformerChain


class Rename(Transformer):
    def __init__(self, source, target):
        self.source = source
        self.target = target

    def __default__(self, data, children, meta):
        return Tree(self.target if data == self.source else data, children, meta)


class ReverseChain(TransformerChain):
    reverse_order = True


def test_reverse_chain_runs_from_right_to_left():
    chain = ReverseChain(Rename('middle', 'end'), Rename('start', 'middle'))
    assert chain.transform(Tree('start', [])).data == 'end'
