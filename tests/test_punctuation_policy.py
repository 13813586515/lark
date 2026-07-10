from unittest import TestCase

class TestFeature(TestCase):
 def test_contract(self):
  from lark.punctuation_policy import has_valid_punctuation_spacing
  assert has_valid_punctuation_spacing('hello, world!')
