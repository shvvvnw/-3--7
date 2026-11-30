"""POPCNT arithmetic and its indirect addressing semantics."""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from alu import popcount
from codec import encode_program
from parser import parse_program
from vm import VirtualMachine


class AluTests(unittest.TestCase):
    """Verify bit counts, invalid input and destination overlap."""

    def test_known_values(self):
        cases = [(0, 0), (1, 1), (13, 3), (255, 8), (134217727, 27)]
        for value, expected in cases:
            with self.subTest(value=value):
                self.assertEqual(popcount(value), expected)

    def test_all_small_values(self):
        for value in range(1024):
            self.assertEqual(popcount(value), bin(value).count("1"))

    def test_invalid_values(self):
        for value in (-1, 134217728, True, 1.5):
            with self.assertRaises(ValueError):
                popcount(value)

    def test_demonstration_program(self):
        source = (ROOT / "examples/popcnt.asm").read_text()
        machine = VirtualMachine()
        machine.execute(encode_program(parse_program(source)))
        actual = [machine.memory.read(i) for i in range(200, 203)]
        self.assertEqual(actual, [3, 0, 27])
        self.assertEqual(machine.memory.read(100), 13)

    def test_in_place_and_pointer_overlap(self):
        for target in (0, 100):
            source = f"LOAD 100, 13\nLOAD 0, 100\nPOPCNT 0, {target}"
            machine = VirtualMachine()
            machine.execute(encode_program(parse_program(source)))
            self.assertEqual(machine.memory.read(target), 3)
