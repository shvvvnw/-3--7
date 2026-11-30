"""Parse a small assembly language without third-party dependencies."""

import re

from specification import Instruction

INTEGER = re.compile(r"(?:[0-9]+|0[xX][0-9a-fA-F]+|0[bB][01]+)\Z")


def parse_number(token):
    """Accept unsigned decimal, hexadecimal and binary integer literals."""
    if not INTEGER.fullmatch(token):
        raise ValueError(f"Неверное целое число: {token!r}")
    base = 0 if token.lower().startswith(("0x", "0b")) else 10
    return int(token, base)


def parse_line(line):
    """Parse one nonempty instruction; semicolon starts a comment."""
    parts = line.split(maxsplit=1)
    mnemonic = parts[0].upper()
    arguments = parts[1].split(",") if len(parts) > 1 else []
    operands = tuple(parse_number(arg.strip()) for arg in arguments)
    return Instruction(mnemonic, operands)


def parse_program(text):
    """Translate source text into instructions with line-aware errors."""
    instructions = []
    for number, line in enumerate(text.splitlines(), start=1):
        line = line.split(";", maxsplit=1)[0].strip()
        if not line:
            continue
        try:
            instructions.append(parse_line(line))
        except ValueError as error:
            raise ValueError(f"Строка {number}: {error}") from error
    return instructions
