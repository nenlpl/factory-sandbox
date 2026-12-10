import unittest

from farewell import farewell


class TestFarewell(unittest.TestCase):
    def test_farewell(self):
        self.assertEqual(farewell("Ann"), "Farewell, Ann!")


if __name__ == "__main__":
    unittest.main()
