from unittest import TestCase

class TestFeature(TestCase):
 def test_contract(self):
  from lark.range_metrics import source_range_length
  assert source_range_length((4,6))==3
