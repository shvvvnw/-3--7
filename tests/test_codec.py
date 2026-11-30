"""Independent golden bytes from variant 7 and binary validation."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from codec import decode_instruction, decode_program, encode_program
from parser import parse_program

GOLDEN = (
    ("LOAD 716, 605", "17 B3 00 00 74 09 00 00 00 00 00 00 00"),
    ("READ 382, 158, 180", "AA 5F 00 00 78 02 00 00 2D 00 00 00 00"),
    ("WRITE 781, 200, 766", "79 C3 00 00 20 83 BF 00 00 00 00 00 00"),
    ("POPCNT 146, 214", "A7 24 00 00 58 03 00 00 00 00 00 00 00"),
)


class CodecTests(unittest.TestCase):
    """Verify byte-level compatibility and field boundaries."""

    def test_pdf_bytes(self):
        for source, hex_bytes in GOLDEN:
            with self.subTest(source=source):
                program = parse_program(source)
                expected = bytes.fromhex(hex_bytes)
                self.assertEqual(encode_program(program), expected)
                self.assertEqual(decode_instruction(expected), program[0])

    def test_maximum_fields(self):
        source = "\n".join([
            "LOAD 268435455, 134217727",
            "READ 268435455, 268435455, 4095",
            "WRITE 268435455, 4095, 268435455",
            "POPCNT 268435455, 268435455",
        ])
        program = parse_program(source)
        self.assertEqual(list(decode_program(encode_program(program))),
                         program)

    def test_invalid_binary(self):
        invalid = [b"", b"\x17", bytes(13), bytes([63]) + bytes(12)]
        invalid.append(bytes.fromhex(GOLDEN[0][1])[:-1] + b"\x80")
        for data in invalid:
            with self.subTest(data=data):
                with self.assertRaises(ValueError):
                    decode_instruction(data)
        with self.assertRaises(ValueError):
            list(decode_program(b"x" * 14))

    def test_empty_binary_program(self):
        self.assertEqual(list(decode_program(b"")), [])


if __name__ == "__main__":
    unittest.main()
