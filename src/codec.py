"""Перевод между полями команды и машинными байтами."""

from .isa import BY_OPCODE, OP_BITS


def encode(fields):
    """Упаковывает проверенные поля, начиная с младших битов."""
    opcode, *values = fields
    fmt = BY_OPCODE[opcode]
    word = opcode
    shift = OP_BITS
    for value, (_, width) in zip(values, fmt.fields):
        word |= value << shift
        shift += width
    return word.to_bytes(fmt.size, "little")
