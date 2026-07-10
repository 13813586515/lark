from unittest import TestCase

class TestFeature(TestCase):
 def test_contract(self):
  from lark.tree_paths import child_path
  assert child_path('/',2)=='/2'
