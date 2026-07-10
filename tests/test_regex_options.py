from unittest import TestCase

class TestFeature(TestCase):
 def test_contract(self):
  from lark.regex_options import decode_regex_options
  assert decode_regex_options('i|m')=={'i','m'}
