"""Память, выполнение и диагностика неверного байт-кода."""

from pathlib import Path
import unittest

from src.assembler import parse_program
from src.codec import encode
from src.machine import Machine


EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


def run_example(name):
    """Собирает и исполняет программу из каталога примеров."""
    program = parse_program((EXAMPLES / name).read_text(encoding="utf-8"))
    machine = Machine(b"".join(encode(fields) for fields in program))
    machine.run()
    return machine


class MachineTests(unittest.TestCase):
    def test_copy(self):
        machine = run_example("copy.yaml")
        for start in (200, 220):
            self.assertEqual(list(machine.dump(start, start + 2).values()),
                             [7, -2, 11])

    def test_unified_memory(self):
        # Запись в байт будущей команды меняет её константу с 0 на 64.
        rows = [(6, 0, 1), (3, 9, 0), (6, 1, 0)]
        machine = Machine(b"".join(encode(row) for row in rows))
        machine.run()
        self.assertEqual(machine.registers[1], 64)

    def test_invalid_bytecode(self):
        for code in (b"\x00", b"\x02\x00"):
            with self.subTest(code=code), self.assertRaisesRegex(
                    ValueError, "PC=0"):
                Machine(code).run()

    def test_invalid_ranges(self):
        for bounds in [(-1, 0), (7, 6), (0, 1 << 21)]:
            with self.subTest(bounds=bounds), self.assertRaises(ValueError):
                Machine(b"").dump(*bounds)
