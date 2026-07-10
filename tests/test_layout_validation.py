from unittest import TestCase

class TestFeature(TestCase):
 def test_contract(self):
  from lark.layout_validation import is_valid_indentation
  assert is_valid_indentation(8,1)
