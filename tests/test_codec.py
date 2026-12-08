"""Четыре эталона машинного кода из спецификации."""

from pathlib import Path
import unittest

from src.assembler import parse_program
from src.codec import encode


class EncodingTests(unittest.TestCase):
    def test_reference_bytes(self):
        path = Path(__file__).resolve().parents[1] / "examples/spec.yaml"
        fields = parse_program(path.read_text(encoding="utf-8"))
        expected = ["c6 8a 01 00", "4a 04 70 10 00",
                    "6b 8a 22", "a9 0e 00"]
        self.assertEqual([encode(row) for row in fields],
                         [bytes.fromhex(case) for case in expected])
