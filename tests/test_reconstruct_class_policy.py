from lark import Lark
from lark.reconstruct import Reconstructor


def test_standard_reconstructor_inserts_identifier_spaces():
    parser = Lark('start: NAME NAME\nNAME: /[a-z]+/\n%ignore " "', maybe_placeholders=False)
    assert Reconstructor(parser).reconstruct(parser.parse('left right')) == 'left right'
