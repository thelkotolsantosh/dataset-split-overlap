from io import StringIO
import subprocess
import sys
import unittest

from audit import audit


class OverlapTests(unittest.TestCase):
    def test_three_splits(self):
        report = audit(StringIO("entity,split\nx,a\nx,b\nx,b\nx,c"))
        self.assertEqual(report["affected_rows"], 4)
        self.assertEqual(report["overlaps"], {"x": {"a": 1, "b": 2, "c": 1}})
        self.assertEqual(len(report["pairs"]), 3)
        self.assertTrue(all(pair["shared_entities"] == 1 for pair in report["pairs"]))

    def test_same_split(self):
        self.assertEqual(audit(StringIO("entity,split\nx,a\nx,a"))["affected_rows"], 0)

    def test_bad_rows(self):
        for data in ["wrong,header", "entity,split\nx,", "entity,split\na,b,c"]:
            with self.subTest(data=data), self.assertRaises(ValueError):
                audit(StringIO(data))

    def test_example_gate(self):
        result = subprocess.run([sys.executable, "audit.py", "examples/sessions.csv",
                                 "--fail-on-overlap"], capture_output=True, text=True)
        self.assertEqual(result.returncode, 1)
        self.assertIn("device-A", result.stdout)
