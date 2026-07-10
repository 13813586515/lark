from unittest import TestCase

class TestFeature(TestCase):
 def test_contract(self):
  from lark.cache_index import GrammarCacheIndex
  x=GrammarCacheIndex();x.store('A: B','p');assert x.load('A: B')=='p'
