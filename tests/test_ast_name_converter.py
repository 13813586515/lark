import types
from lark import ast_utils


class ValueNode(ast_utils.Ast):
    pass


def test_default_ast_name_conversion_is_unchanged():
    module = types.SimpleNamespace(ValueNode=ValueNode)
    transformer = ast_utils.create_transformer(module)
    assert hasattr(transformer, 'value_node')
