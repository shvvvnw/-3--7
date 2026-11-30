"""Tests of data memory and inclusive CSV dumps."""

import csv
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from memory import Memory, check_range, dump_csv
from specification import ADDRESS_LIMIT, VALUE_LIMIT


class MemoryTests(unittest.TestCase):
    """Check address boundaries, zero initialization and dump format."""

    def test_zero_and_last_cell(self):
        memory = Memory()
        self.assertEqual(memory.read(123), 0)
        memory.write(ADDRESS_LIMIT - 1, VALUE_LIMIT - 1)
        self.assertEqual(memory.read(ADDRESS_LIMIT - 1), VALUE_LIMIT - 1)

    def test_invalid_address_and_value(self):
        memory = Memory()
        for address in (-1, ADDRESS_LIMIT, True):
            with self.assertRaises(ValueError):
                memory.read(address)
            with self.assertRaises(ValueError):
                memory.write(address, 0)
        for value in (-1, VALUE_LIMIT, True):
            with self.assertRaises(ValueError):
                memory.write(0, value)

    def test_bad_range(self):
        for start, end in [(2, 1), (-1, 1), (0, ADDRESS_LIMIT)]:
            with self.assertRaises(ValueError):
                check_range(start, end)

    def test_csv_includes_both_ends(self):
        memory = Memory()
        memory.write(11, 42)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "dump.csv"
            dump_csv(memory, path, 10, 12)
            with path.open(newline="") as stream:
                rows = list(csv.reader(stream))
        self.assertEqual(rows, [
            ["address", "value"], ["10", "0"], ["11", "42"], ["12", "0"],
        ])
