"""Virtual machine with separate immutable code and mutable data memory."""

from alu import popcount
from codec import decode_program
from memory import Memory


class VirtualMachine:
    """Execute instructions sequentially until the code ends."""

    def __init__(self):
        """Create the data memory and instruction dispatch table."""
        self.memory = Memory()
        self.handlers = {
            "LOAD": self.load,
            "READ": self.read,
            "WRITE": self.write,
            "POPCNT": self.popcnt,
        }

    def load(self, address, constant):
        """LOAD B,C: M[B] = C."""
        self.memory.write(address, constant)

    def read(self, pointer, target, offset):
        """READ B,C,D: M[C] = M[M[B] + D]."""
        source = self.memory.read(pointer) + offset
        self.memory.write(target, self.memory.read(source))

    def write(self, source, offset, pointer):
        """WRITE B,C,D: M[M[D] + C] = M[B]."""
        target = self.memory.read(pointer) + offset
        self.memory.write(target, self.memory.read(source))

    def execute(self, code):
        """Decode and execute commands; annotate failures with their index."""
        count = 0
        for instruction in decode_program(code):
            count += 1
            handler = self.handlers.get(instruction.mnemonic)
            if handler is None:
                raise ValueError("Эта операция ещё не реализована")
            try:
                handler(*instruction.operands)
            except ValueError as error:
                raise ValueError(f"Команда {count}: {error}") from error
        return count

    def popcnt(self, pointer, target):
        """POPCNT B,C: M[C] = popcount(M[M[B]])."""
        address = self.memory.read(pointer)
        value = self.memory.read(address)
        self.memory.write(target, popcount(value))
