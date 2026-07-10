from unittest import TestCase

class TestFeature(TestCase):
 def test_contract(self):
  from lark import Token
  from lark.token_ranges import token_source_range
  assert token_source_range(Token('W','abc',start_pos=4,end_pos=7))==(4,7)
