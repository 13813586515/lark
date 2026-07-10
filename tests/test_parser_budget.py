from unittest import TestCase

class TestFeature(TestCase):
 def test_contract(self):
  from lark.parser_budget import parser_budget_milliseconds
  assert parser_budget_milliseconds(1.5)==1500
