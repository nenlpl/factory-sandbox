import io
import unittest
from contextlib import redirect_stdout

import hello


class TestHello(unittest.TestCase):
    def test_main_prints_hello_world_in_english_and_italian(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            hello.main()
        self.assertEqual(buf.getvalue(), "hello world\nciao mondo\n")


if __name__ == "__main__":
    unittest.main()
