import contextlib
import io
import unittest

from hello import greet, main


class GreetTest(unittest.TestCase):
    def test_greet(self):
        self.assertEqual(greet("Bob"), "Hello Bob, nice to meet you")


class MainTest(unittest.TestCase):
    def test_main_prints_greeting(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            main(["Alice"])
        self.assertEqual(out.getvalue(), "Hello Alice, nice to meet you\n")


if __name__ == "__main__":
    unittest.main()
