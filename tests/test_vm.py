"""Memory instructions and end-to-end array copying."""

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from codec import encode_program
from parser import parse_program
from specification import ADDRESS_LIMIT
from vm import VirtualMachine


def execute_source(source):
    """Assemble and execute source in a new virtual machine."""
    machine = VirtualMachine()
    machine.execute(encode_program(parse_program(source)))
    return machine.memory


class VirtualMachineTests(unittest.TestCase):
    """Check actual command semantics, including indirect addressing."""

    def test_copy_array(self):
        source = (ROOT / "examples/copy_array.asm").read_text()
        memory = execute_source(source)
        expected = [10, 20, 30, 40, 50]
        self.assertEqual([memory.read(i) for i in range(100, 105)], expected)
        self.assertEqual([memory.read(i) for i in range(200, 205)], expected)

    def test_indirect_read_and_write(self):
        source = "\n".join([
            "LOAD 3, 100", "LOAD 102, 77", "READ 3, 4, 2",
            "LOAD 5, 200", "WRITE 4, 3, 5",
        ])
        memory = execute_source(source)
        self.assertEqual(memory.read(4), 77)
        self.assertEqual(memory.read(203), 77)

    def test_overlapping_pointer_and_target(self):
        memory = execute_source("LOAD 0, 10\nLOAD 10, 8\nREAD 0, 0, 0")
        self.assertEqual(memory.read(0), 8)

    def test_calculated_address_overflow(self):
        machine = VirtualMachine()
        machine.memory.cells[0] = ADDRESS_LIMIT - 1
        for source in ("READ 0, 1, 1", "WRITE 1, 1, 0"):
            with self.assertRaisesRegex(ValueError, "Адрес вне памяти"):
                machine.execute(encode_program(parse_program(source)))

    def test_code_is_separate_from_data(self):
        code = encode_program(parse_program("LOAD 0, 23\nLOAD 1, 42"))
        machine = VirtualMachine()
        self.assertEqual(machine.execute(code), 2)
        self.assertEqual(machine.memory.read(1), 42)
        self.assertEqual(len(code), 26)

    def test_empty_program(self):
        self.assertEqual(VirtualMachine().execute(b""), 0)
