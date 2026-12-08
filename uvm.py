"""Ассемблер учебной виртуальной машины."""

import argparse
from pathlib import Path
import sys

import yaml

from src.assembler import parse_program
from src.codec import encode


def assemble(args):
    """Записывает байт-код и по запросу показывает поля или байты."""
    program = parse_program(args.source.read_text(encoding="utf-8-sig"))
    chunks = [encode(fields) for fields in program]
    args.output.write_bytes(b"".join(chunks))
    if args.fields:
        for fields in program:
            print(", ".join(f"{k}={v}" for k, v in zip("ABCD", fields)))
    if args.test:
        for chunk in chunks:
            print(", ".join(f"0x{byte:02X}" for byte in chunk))
    print(f"Команд: {len(program)}")


def main():
    """Обрабатывает аргументы командной строки."""
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    asm = commands.add_parser("asm", help="собрать программу")
    asm.add_argument("source", type=Path)
    asm.add_argument("output", type=Path)
    asm.add_argument("--test", action="store_true")
    asm.add_argument("--fields", action="store_true")
    asm.set_defaults(action=assemble)
    args = parser.parse_args()
    try:
        args.action(args)
    except (OSError, ValueError, yaml.YAMLError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
