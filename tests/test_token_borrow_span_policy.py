from lark import Token


class GeneratedToken(Token):
    recalculate_span = True


def test_borrowed_generated_token_recalculates_its_span():
    source = Token('NAME', 'before', 3, 1, 4, 1, 10, 9)

    generated = GeneratedToken.new_borrow_pos('NAME', 'x', source)

    assert generated.end_pos == 4
    assert generated.end_column == 5
