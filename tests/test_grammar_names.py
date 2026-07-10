from unittest import TestCase

class TestFeature(TestCase):
 def test_contract(self):
  from lark.grammar_names import normalize_grammar_name
  assert normalize_grammar_name('Common.JSON')=='common/json'
