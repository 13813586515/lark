from unittest import TestCase

class TestFeature(TestCase):
 def test_contract(self):
  from lark.lexer_modes import encode_lexer_modes
  assert encode_lexer_modes(['m','i'])=='i,m'
