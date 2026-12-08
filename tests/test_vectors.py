"""Дамп исходного и результирующего векторов после полного запуска CLI."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
CASES = {
    "mixed": ([-4, 0, 7, -1, 12, 0, -8, 3, 5],
              [-1, 0, 1, -1, 1, 0, -1, 1, 1]),
    "limits": ([-1048576, -1, 0, 1, 1048575, -7, 7, -99, 99],
               [-1, -1, 0, 1, 1, -1, 1, -1, 1]),
    "zero": ([0] * 9, [0] * 9),
}


class VectorTests(unittest.TestCase):
    def test_cli_vectors(self):
        for name, (original, expected) in CASES.items():
            with self.subTest(name=name), tempfile.TemporaryDirectory() as tmp:
                code = Path(tmp) / "vector.bin"
                dump = Path(tmp) / "memory.json"
                cli = [sys.executable, str(ROOT / "uvm.py")]
                source = ROOT / "examples" / f"vector_{name}.yaml"
                subprocess.run([*cli, "asm", source, code], check=True,
                               capture_output=True)
                subprocess.run([*cli, "run", code, dump, "--range",
                                "300", "328"], check=True, capture_output=True)
                data = json.loads(dump.read_text(encoding="utf-8"))
                self.assertEqual([data[str(i)] for i in range(300, 309)],
                                 original)
                self.assertEqual([data[str(i)] for i in range(320, 329)],
                                 expected)
