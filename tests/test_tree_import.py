from unittest import TestCase

class TestFeature(TestCase):
 def test_contract(self):
  from lark import Tree
  from lark.tree_import import tree_from_mapping
  assert tree_from_mapping({'name':'r'})==Tree('r',[])
