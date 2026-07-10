from unittest import TestCase

class TestFeature(TestCase):
 def test_contract(self):
  from lark.token_reconstruction import reconstruct_tokens
  assert reconstruct_tokens(['hello','world'])=='hello world'
