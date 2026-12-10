import unittest

from goodbye import goodbye


class GoodbyeTest(unittest.TestCase):
    def test_goodbye(self):
        self.assertEqual(goodbye("Ana"), "Goodbye, Ana!")


if __name__ == "__main__":
    unittest.main()
