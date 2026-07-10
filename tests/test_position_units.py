from unittest import TestCase

class TestFeature(TestCase):
 def test_contract(self):
  from lark.position_units import character_span
  assert character_span('a value','value')==(2,7)
