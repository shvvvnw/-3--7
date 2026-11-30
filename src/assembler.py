"""Assembler: source text to intermediate representation and machine code."""

import argparse
from pathlib import Path

from cli_common import check_distinct_paths, run_cli, write_binary
from codec import encode_instruction, encode_program, format_bytes
from parser import parse_program


def arguments(argv=None):
    """Read required source/output paths and optional test mode."""
    parser = argparse.ArgumentParser(description="Ассемблер УВМ, вариант 7")
    parser.add_argument("source", help="Исходный файл .asm")
    parser.add_argument("output", help="Выходной файл .bin")
    parser.add_argument("--test", action="store_true", help="Вывести байты")
    parser.add_argument("--ir", action="store_true", help="Показать поля")
    return parser.parse_args(argv)


def main(argv=None):
    """Assemble the program, save binary output and optional diagnostics."""
    args = arguments(argv)
    check_distinct_paths(args.source, args.output)
    text = Path(args.source).read_text(encoding="utf-8-sig")
    program = parse_program(text)
    write_binary(args.output, encode_program(program))
    print(f"Ассемблировано команд: {len(program)}")
    if args.ir:
        for instruction in program:
            fields = instruction.fields().items()
            print(", ".join(f"{key}={value}" for key, value in fields))
    if args.test:
        for instruction in program:
            print(format_bytes(encode_instruction(instruction)))


if __name__ == "__main__":
    run_cli(main)
