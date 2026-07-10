from unittest import TestCase

class TestFeature(TestCase):
 def test_contract(self):
  from lark import Tree
  from lark.ambiguity_scores import ambiguity_score
  assert ambiguity_score(Tree('r',[Tree('x',[])]))==2
