"""Intermediate representation and malformed assembly tests."""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from parser import parse_program


class ParserTests(unittest.TestCase):
    """Check fields against the PDF and reject invalid source text."""

    def test_specification_fields(self):
        source = (ROOT / "examples/spec_tests.asm").read_text()
        actual = [item.fields() for item in parse_program(source)]
        expected = [
            {"A": 23, "B": 716, "C": 605},
            {"A": 42, "B": 382, "C": 158, "D": 180},
            {"A": 57, "B": 781, "C": 200, "D": 766},
            {"A": 39, "B": 146, "C": 214},
        ]
        self.assertEqual(actual, expected)

    def test_literals_comments_and_case(self):
        program = parse_program("; comment\n load 0002, 0b101 ; x\n")
        self.assertEqual(program[0].operands, (2, 5))
        self.assertEqual(parse_program("LOAD 0x10, 0xFF")[0].operands,
                         (16, 255))

    def test_invalid_source(self):
        invalid = [
            "ADD 1, 2", "LOAD 1", "LOAD 1, 2, 3", "LOAD -1, 2",
            "LOAD 1, 1.5", "LOAD 1 2", "LOAD , 2", "LOAD 1,",
            "LOAD 268435456, 1", "LOAD 1, 134217728",
            "READ 0, 1, 4096", "WRITE 0, 4096, 1",
        ]
        for source in invalid:
            with self.subTest(source=source):
                with self.assertRaisesRegex(ValueError, "Строка 1"):
                    parse_program(source)

    def test_empty_program(self):
        self.assertEqual(parse_program("\n; only a comment"), [])


if __name__ == "__main__":
    unittest.main()
