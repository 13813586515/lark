from unittest import TestCase

class TestFeature(TestCase):
 def test_contract(self):
  from lark.ambiguity_choice import choose_ranked_candidate
  assert choose_ranked_candidate([(1,'a'),(3,'b')])=='b'
