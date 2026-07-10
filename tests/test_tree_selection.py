from unittest import TestCase

class TestFeature(TestCase):
 def test_contract(self):
  from lark import Tree
  from lark.tree_selection import select_tree_path
  t=Tree('r',[Tree('x',[])]);assert select_tree_path(t,'$.0')==t.children[0]
