"""Проверка полей из спецификации, стр. 40–41."""

from pathlib import Path
import unittest

from src.assembler import parse_program


EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


class ParserTests(unittest.TestCase):
    def test_reference_fields(self):
        program = parse_program((EXAMPLES / "spec.yaml").read_text("utf-8"))
        self.assertEqual(program, [(6, 88, 98), (2, 137, 14, 4),
                                   (3, 333, 69), (1, 85, 3)])

    def test_invalid_operands(self):
        for op in ["{op: load, dst: 128, value: 1}", "{op: ge}",
                   "{op: read, dst: 2}", "{op: write, src: 0, addr: -1}",
                   "{op: load, dst: 0, value: true}"]:
            with self.subTest(op=op), self.assertRaises(ValueError):
                parse_program("program: [" + op + "]")
