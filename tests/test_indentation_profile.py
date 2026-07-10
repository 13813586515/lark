from unittest import TestCase

class TestFeature(TestCase):
 def test_contract(self):
  from lark.indentation_profile import indentation_columns
  assert indentation_columns('\t  ')==6
