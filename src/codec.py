"""Encode and decode fixed 13-byte little-endian instructions."""

from specification import (
    COMMAND_BYTES, FIELD_NAMES, Instruction, OPCODE_BITS, OPERATIONS,
)

OPCODE_MASK = (1 << OPCODE_BITS) - 1
BY_OPCODE = {op.opcode: name for name, op in OPERATIONS.items()}


def encode_instruction(instruction):
    """Pack A and operand fields starting from the least significant bit."""
    operation = OPERATIONS[instruction.mnemonic]
    word = operation.opcode
    shift = OPCODE_BITS
    for value, width in zip(instruction.operands, operation.widths):
        word |= value << shift
        shift += width
    return word.to_bytes(COMMAND_BYTES, "little")


def encode_program(program):
    """Concatenate encoded instructions without headers or separators."""
    return b"".join(encode_instruction(item) for item in program)


def decode_instruction(data):
    """Decode one command, rejecting unknown opcodes and nonzero padding."""
    if len(data) != COMMAND_BYTES:
        raise ValueError(f"Команда должна занимать {COMMAND_BYTES} байт")
    word = int.from_bytes(data, "little")
    opcode = word & OPCODE_MASK
    if opcode not in BY_OPCODE:
        raise ValueError(f"Неизвестный код операции: {opcode}")
    mnemonic = BY_OPCODE[opcode]
    remainder = word >> OPCODE_BITS
    operands = []
    for width in OPERATIONS[mnemonic].widths:
        operands.append(remainder & ((1 << width) - 1))
        remainder >>= width
    if remainder:
        raise ValueError("Неиспользуемые биты команды должны быть нулевыми")
    return Instruction(mnemonic, tuple(operands))


def decode_program(data):
    """Yield decoded commands in program order."""
    if len(data) % COMMAND_BYTES:
        raise ValueError(f"Размер программы должен быть кратен {COMMAND_BYTES}")
    for offset in range(0, len(data), COMMAND_BYTES):
        yield decode_instruction(data[offset:offset + COMMAND_BYTES])


def format_bytes(data):
    """Format bytes exactly like the hexadecimal examples in the PDF."""
    return ", ".join(f"0x{value:02X}" for value in data)
