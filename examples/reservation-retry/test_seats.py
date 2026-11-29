import unittest
from seats import Store, reserve

class Reservations(unittest.TestCase):
    def test_repeat(self):
        store = Store()
        self.assertEqual(1, reserve(store, 'r', lambda seat: None))
        self.assertEqual(1, reserve(store, 'r', lambda seat: None))
        self.assertEqual(1, len(store.rows))
