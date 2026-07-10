from lark.ast_utils import UppercaseAstTransformer


def test_uppercase_ast_transformer_exposes_name_policy():
    transformer = UppercaseAstTransformer()
    assert transformer.ast_name_converter('ValueNode') == 'VALUENODE'
