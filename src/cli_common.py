"""Shared CLI error handling and safe output paths."""

import sys
from pathlib import Path


def check_distinct_paths(source, output):
    """Do not overwrite the input program with generated output."""
    source = Path(source)
    output = Path(output)
    if source.resolve() == output.resolve():
        raise ValueError("Входной и выходной файлы должны отличаться")
    if output.exists() and source.samefile(output):
        raise ValueError("Вход и выход указывают на один файл")


def write_binary(path, data):
    """Create output directory and save generated machine code."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def run_cli(main):
    """Report user errors without a Python traceback, returning status 1."""
    try:
        main()
    except (ValueError, OSError, UnicodeError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        raise SystemExit(1) from None
