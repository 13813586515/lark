from lark import Transformer, Tree
from lark.visitors import TransformerChain


class CustomChain(TransformerChain):
    pass


class CustomTransformer(Transformer):
    chain_type = CustomChain


def test_transformer_selects_chain_type():
    chain = CustomTransformer() * Transformer()
    assert isinstance(chain, CustomChain)
    assert chain.transform(Tree('start', [])).data == 'start'
