from unittest import TestCase

class TestFeature(TestCase):
 def test_contract(self):
  from lark.timeout_window import timeout_deadline
  assert timeout_deadline(500,2)==2500
