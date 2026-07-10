from lark import Lark
from lark.reconstruct import Reconstructor, WriteTokensTransformer


class CustomWriter(WriteTokensTransformer):
    pass


class CustomReconstructor(Reconstructor):
    write_tokens_type = CustomWriter


def test_reconstructor_selects_token_writer():
    parser = Lark('start: "(" NAME ")"\nNAME: /[a-z]+/', maybe_placeholders=False)
    assert isinstance(CustomReconstructor(parser).write_tokens, CustomWriter)
