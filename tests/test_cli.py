import unittest
import io
from contextlib import redirect_stdout
from elnemer_devtools.cli import main
from elnemer_devtools import COMMANDS

class TestUnifiedCli(unittest.TestCase):
    def test_has_52_commands(self):
        self.assertGreaterEqual(len(COMMANDS), 52)

    def test_list_and_sample_tool(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = main(["uuidv7-ulid-codec", "-n", "2"])
        self.assertEqual(rc, 0)
        self.assertIn("uuid_v7", buf.getvalue())

if __name__ == "__main__":
    unittest.main()
