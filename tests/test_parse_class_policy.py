from lark import Lark
from lark.exceptions import ConfigurationError


def test_standard_lark_still_requires_ambiguous_start_selection():
    parser = Lark('first: "a"\nsecond: "b"', parser='lalr', start=['first', 'second'])
    try: parser.parse('a')
    except ConfigurationError: pass
    else: raise AssertionError('ambiguous start must be explicit')
