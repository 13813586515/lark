from unittest import TestCase

class TestFeature(TestCase):
 def test_contract(self):
  from lark.source_slices import slice_utf8_source
  assert slice_utf8_source('a value',(2,7))=='value'
