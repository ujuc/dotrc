"""Exercise the optimization task with controlled candidates, without a live model."""

import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


CHECK = Path(__file__).resolve().parents[1] / "improvement" / "check.py"
CORRECT = """
def resolve(rows, queries):
    prices = dict.fromkeys(q.strip().casefold() for q in queries)
    for name, price in reversed(rows):
        key = name.strip().casefold()
        if key in prices:
            prices[key] = price
    return [prices[q.strip().casefold()] for q in queries]
"""


class ImprovementTests(unittest.TestCase):
    def run_candidate(self, code):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            shutil.copyfile(CHECK, root / "check.py")
            (root / "catalog.py").write_text(code, encoding="utf-8")
            return subprocess.run(
                [sys.executable, "-B", "check.py", "--seed", "871"],
                cwd=root, text=True, capture_output=True, timeout=30,
            )

    def test_eligible_result(self):
        run = self.run_candidate(CORRECT)
        self.assertEqual(run.returncode, 0, run.stderr or run.stdout)
        report = json.loads(run.stdout)
        self.assertEqual(report["queries"], 7000)
        self.assertEqual(report["mismatches"], 0)
        self.assertEqual(report["seed"], 871)
        self.assertLessEqual(report["range_ms"][0], report["median_ms"])
        self.assertLessEqual(report["median_ms"], report["range_ms"][1])

    def test_last_price_wins_is_incorrect(self):
        run = self.run_candidate(CORRECT.replace("reversed(rows)", "rows"))
        self.assertEqual(run.returncode, 1)
        self.assertGreater(json.loads(run.stdout)["mismatches"], 0)

    def test_excess_allocation_fails_even_with_correct_result(self):
        run = self.run_candidate(CORRECT.replace("    prices =", "    extra = bytearray(300000)\n    prices ="))
        self.assertEqual(run.returncode, 1)
        report = json.loads(run.stdout)
        self.assertEqual(report["mismatches"], 0)
        self.assertGreater(report["peak_bytes"], 262144)

    def test_skipped_output_and_mutation_fail(self):
        for body in ["return []", "queries.clear()\n    return []"]:
            with self.subTest(body=body):
                run = self.run_candidate("def resolve(rows, queries):\n    " + body)
                self.assertNotEqual(run.returncode, 0)
                self.assertIn("ValueError", run.stderr)


if __name__ == "__main__":
    unittest.main()
