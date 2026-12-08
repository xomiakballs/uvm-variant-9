"""Разбор программы на YAML."""

import yaml

from .isa import FORMATS, mask


def parse_instruction(item):
    """Проверяет мнемонику и возвращает числовые поля A, B, C, D."""
    if not isinstance(item, dict):
        raise ValueError("ожидается словарь команды")
    op = item.get("op")
    if not isinstance(op, str) or op not in FORMATS:
        raise ValueError(f"неизвестная операция {op!r}")
    fmt = FORMATS[op]
    names = {name for name, _ in fmt.fields}
    if set(item) != names | {"op"}:
        raise ValueError(f"{op}: ожидаются поля {', '.join(sorted(names))}")
    fields = [fmt.opcode]
    for name, width in fmt.fields:
        value = item[name]
        lower = -(1 << (width - 1)) if name == "value" else 0
        if type(value) is not int or not lower <= value <= mask(width):
            raise ValueError(f"{name}: ожидается число от {lower} "
                             f"до {mask(width)}")
        fields.append(value & mask(width))
    return tuple(fields)


def parse_program(text):
    """Читает список команд; ошибка содержит номер команды с единицы."""
    data = yaml.safe_load(text)
    if not isinstance(data, dict) or set(data) != {"program"}:
        raise ValueError("ожидается документ с ключом program")
    if not isinstance(data["program"], list):
        raise ValueError("program должен содержать список команд")
    result = []
    for number, item in enumerate(data["program"], 1):
        try:
            result.append(parse_instruction(item))
        except ValueError as error:
            raise ValueError(f"команда {number}: {error}") from error
    return result
