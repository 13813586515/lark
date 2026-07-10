from unittest import TestCase

class TestFeature(TestCase):
 def test_contract(self):
  from lark.retry_schedule import retry_schedule
  assert retry_schedule(3)==[1,2,3]
