from unittest import TestCase

class TestFeature(TestCase):
 def test_contract(self):
  from lark.failure_budget import allowed_attempts
  assert allowed_attempts(3)==4
