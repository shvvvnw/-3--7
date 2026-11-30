"""Instruction fields for variant 7, ordered from low to high bits."""

from dataclasses import dataclass

COMMAND_BYTES = 13
OPCODE_BITS = 6
ADDRESS_BITS = 28
CONSTANT_BITS = 27
OFFSET_BITS = 12
ADDRESS_LIMIT = 1 << ADDRESS_BITS
VALUE_LIMIT = 1 << CONSTANT_BITS


@dataclass(frozen=True)
class Operation:
    """Opcode and widths of the B, C and optional D fields."""

    opcode: int
    widths: tuple


OPERATIONS = {
    "LOAD": Operation(23, (ADDRESS_BITS, CONSTANT_BITS)),
    "READ": Operation(42, (ADDRESS_BITS, ADDRESS_BITS, OFFSET_BITS)),
    "WRITE": Operation(57, (ADDRESS_BITS, OFFSET_BITS, ADDRESS_BITS)),
    "POPCNT": Operation(39, (ADDRESS_BITS, ADDRESS_BITS)),
}
FIELD_NAMES = ("B", "C", "D")


@dataclass(frozen=True)
class Instruction:
    """Validated intermediate representation of one instruction."""

    mnemonic: str
    operands: tuple

    def __post_init__(self):
        """Reject unknown instructions, wrong arity and overflowing fields."""
        if self.mnemonic not in OPERATIONS:
            raise ValueError(f"Неизвестная команда: {self.mnemonic}")
        operation = OPERATIONS[self.mnemonic]
        if len(self.operands) != len(operation.widths):
            raise ValueError(f"{self.mnemonic}: неверное число аргументов")
        for name, value, width in zip(
            FIELD_NAMES, self.operands, operation.widths
        ):
            if type(value) is not int or not 0 <= value < (1 << width):
                raise ValueError(f"{name}: нужно число от 0 до {2**width - 1}")

    def fields(self):
        """Return A, B, C, D fields in the specification's order."""
        result = {"A": OPERATIONS[self.mnemonic].opcode}
        result.update(zip(FIELD_NAMES, self.operands))
        return result
