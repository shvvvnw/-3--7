"""Interpreter CLI: execute a binary program and save a CSV memory dump."""

import argparse
from pathlib import Path

from cli_common import check_distinct_paths, run_cli
from memory import check_range, dump_csv
from vm import VirtualMachine


def arguments(argv=None):
    """Read binary input, CSV output and inclusive address range."""
    parser = argparse.ArgumentParser(description="Интерпретатор УВМ")
    parser.add_argument("binary", help="Входной файл .bin")
    parser.add_argument("dump", help="Выходной дамп .csv")
    parser.add_argument("--start", type=int, required=True)
    parser.add_argument("--end", type=int, required=True)
    return parser.parse_args(argv)


def main(argv=None):
    """Execute from zero-initialized data memory and save selected cells."""
    args = arguments(argv)
    check_distinct_paths(args.binary, args.dump)
    check_range(args.start, args.end)
    code = Path(args.binary).read_bytes()
    machine = VirtualMachine()
    count = machine.execute(code)
    dump_csv(machine.memory, args.dump, args.start, args.end)
    print(f"Выполнено команд: {count}")
    print(f"Дамп памяти [{args.start}, {args.end}]: {args.dump}")


if __name__ == "__main__":
    run_cli(main)
