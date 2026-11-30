"""Sparse data memory with unsigned values and checked addresses."""

import csv
from pathlib import Path

from specification import ADDRESS_LIMIT, VALUE_LIMIT


def check_address(address):
    """Validate an address, including one calculated indirectly."""
    if type(address) is not int or not 0 <= address < ADDRESS_LIMIT:
        raise ValueError(f"Адрес вне памяти: {address}")


def check_range(start, end):
    """Validate inclusive bounds of a memory dump."""
    check_address(start)
    check_address(end)
    if start > end:
        raise ValueError("Начало диапазона больше конца")


class Memory:
    """Unwritten cells are zero; only written cells consume storage."""

    def __init__(self):
        """Create independent, initially zero data memory."""
        self.cells = {}

    def read(self, address):
        """Read one cell after checking its address."""
        check_address(address)
        return self.cells.get(address, 0)

    def write(self, address, value):
        """Store an unsigned value supported by the instruction set."""
        check_address(address)
        if type(value) is not int or not 0 <= value < VALUE_LIMIT:
            raise ValueError(f"Значение вне допустимого диапазона: {value}")
        self.cells[address] = value


def dump_csv(memory, path, start, end):
    """Write address,value rows for an inclusive memory range."""
    check_range(start, end)
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(("address", "value"))
        for address in range(start, end + 1):
            writer.writerow((address, memory.read(address)))
