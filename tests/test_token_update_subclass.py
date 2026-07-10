from lark import Token


class IdentifierToken(Token):
    pass


def test_update_preserves_token_subclass():
    token = IdentifierToken('NAME', 'before', 3, 1, 4, 1, 10, 9)

    updated = token.update(value='after')

    assert isinstance(updated, IdentifierToken)
    assert updated.value == 'after'
