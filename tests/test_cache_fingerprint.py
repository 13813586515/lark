from unittest import TestCase

class TestFeature(TestCase):
 def test_contract(self):
  from lark.cache_fingerprint import grammar_fingerprint
  assert grammar_fingerprint('A: B')==grammar_fingerprint(' a:  b ')
