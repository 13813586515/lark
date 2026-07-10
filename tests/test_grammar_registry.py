from unittest import TestCase

class TestFeature(TestCase):
 def test_contract(self):
  from lark.grammar_registry import GrammarRegistry
  r=GrammarRegistry();r.register(('common','json'),'g');assert r.resolve('common.json')=='g'
