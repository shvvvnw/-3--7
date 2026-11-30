"""Assemble and execute three complete seven-element vector examples."""

import csv
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASES = {
    "vector_zeros_and_masks": [0, 1, 2, 3, 4, 5, 8],
    "vector_mixed": [3, 3, 4, 1, 10, 16, 27],
    "vector_powers": [1, 1, 1, 1, 1, 1, 1],
}


def run_script(script, *arguments):
    """Invoke the actual command-line program from another directory."""
    return subprocess.run(
        [sys.executable, "-B", str(ROOT / "src" / script),
         *(str(argument) for argument in arguments)],
        cwd=ROOT.parent,
        capture_output=True,
        text=True,
        check=True,
    )


class VectorCliTests(unittest.TestCase):
    """Check the generated binary and the saved CSV for each input."""

    def test_all_three_examples(self):
        for name, expected in CASES.items():
            with self.subTest(program=name):
                self.check_example(name, expected)

    def check_example(self, name, expected):
        """Compile, run and compare all seven resulting memory cells."""
        with tempfile.TemporaryDirectory() as directory:
            binary = Path(directory) / "program.bin"
            dump = Path(directory) / "memory.csv"
            source = ROOT / "examples" / f"{name}.asm"
            assembled = run_script("assembler.py", source, binary)
            self.assertIn("Ассемблировано команд: 21", assembled.stdout)
            self.assertEqual(binary.stat().st_size, 21 * 13)
            result = run_script(
                "interpreter.py", binary, dump,
                "--start", 100, "--end", 106,
            )
            self.assertIn("Выполнено команд: 21", result.stdout)
            with dump.open(encoding="utf-8", newline="") as stream:
                rows = list(csv.DictReader(stream))
            self.assertEqual([int(row["address"]) for row in rows],
                             list(range(100, 107)))
            self.assertEqual([int(row["value"]) for row in rows],
                             expected)


if __name__ == "__main__":
    unittest.main()
