"""Форматы команд. Операнды перечислены в порядке полей B, C, D."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Format:
    """Код операции, длина команды в байтах и ширина полей в битах."""

    opcode: int
    size: int
    fields: tuple


OP_BITS = 3
CONST_BITS = 21
REGISTER_COUNT = 128
FORMATS = {
    "load": Format(6, 4, (("dst", 7), ("value", CONST_BITS))),
    "read": Format(2, 5, (("offset", 16), ("dst", 7), ("base", 7))),
    "write": Format(3, 3, (("addr", 12), ("src", 7))),
    "sgn": Format(1, 3, (("dst", 7), ("ptr", 7))),
}
BY_OPCODE = {fmt.opcode: fmt for fmt in FORMATS.values()}


def mask(bits):
    """Маска из bits единиц для выделения поля."""
    return (1 << bits) - 1
