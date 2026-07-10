from unittest import TestCase

class TestFeature(TestCase):
 def test_contract(self):
  from lark import Tree
  from lark.tree_export import tree_to_mapping
  assert tree_to_mapping(Tree('r',[]))=={'data':'r','children':[]}
