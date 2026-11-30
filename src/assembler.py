"""Stage 1 assembler: source text to intermediate representation."""

import argparse
from pathlib import Path

from cli_common import check_distinct_paths, run_cli
from parser import parse_program


def arguments(argv=None):
    """Read required source/output paths and optional test mode."""
    parser = argparse.ArgumentParser(description="Ассемблер УВМ, вариант 7")
    parser.add_argument("source", help="Исходный файл .asm")
    parser.add_argument("output", help="Выходной файл .bin")
    parser.add_argument("--test", action="store_true", help="Вывести поля")
    return parser.parse_args(argv)


def main(argv=None):
    """Parse a program and display its intermediate representation."""
    args = arguments(argv)
    check_distinct_paths(args.source, args.output)
    text = Path(args.source).read_text(encoding="utf-8-sig")
    program = parse_program(text)
    print(f"Разобрано команд: {len(program)}")
    if args.test:
        for instruction in program:
            fields = instruction.fields().items()
            print(", ".join(f"{key}={value}" for key, value in fields))
    print("Этап 1: двоичный файл пока не формируется.")


if __name__ == "__main__":
    run_cli(main)
