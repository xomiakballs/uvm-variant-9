"""Перевод между полями команды и машинными байтами."""

from .isa import BY_OPCODE, OP_BITS, mask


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


def decode(chunk, fmt):
    """Извлекает операнды по очереди, начиная с поля B."""
    word = int.from_bytes(chunk, "little") >> OP_BITS
    fields = [fmt.opcode]
    for _, width in fmt.fields:
        fields.append(word & mask(width))
        word >>= width
    return tuple(fields)
