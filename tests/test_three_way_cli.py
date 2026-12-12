"""Regression coverage for one entity leaking across three splits.

Run from the project root with
    python audit.py examples/three_way.csv --fail-on-overlap
"""

import json
from pathlib import Path
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]
ARGS = [
    'audit.py',
    'examples/three_way.csv',
    '--fail-on-overlap',
]


class CommandLineTest(unittest.TestCase):
    def run_cli(self, args):
        return subprocess.run(
            [sys.executable, "-X", "utf8", *args],
            cwd=ROOT, capture_output=True, encoding="utf-8", timeout=10,
        )

    def test_three_way_report(self):
        result = self.run_cli(ARGS)
        self.assertEqual(result.returncode, 1, result.stderr)
        expected = (
            {'rows_by_split': {'test': 2, 'train': 2, 'validation': 1},
             'entities': 2,
             'affected_rows': 4,
             'overlaps': {'A': {'test': 1,
                                'train': 2,
                                'validation': 1}},
             'pairs': [{'splits': ['test', 'train'],
                        'shared_entities': 1},
                       {'splits': ['test', 'validation'],
                        'shared_entities': 1},
                       {'splits': ['train', 'validation'],
                        'shared_entities': 1}]}
        )
        self.assertEqual(json.loads(result.stdout), expected)

    def test_missing_input_reports_error_without_partial_output(self):
        args = ARGS.copy()
        args[1] = "examples/missing-input.csv"
        result = self.run_cli(args)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertTrue(result.stderr.strip())
        self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
