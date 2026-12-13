"""Сквозной запуск обоих CLI с проверкой каждой ячейки."""

import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASES = [
    ([1, 2, 3, 4, 5, 6, 7], [2, 4, 6, 8, 10, 12, 14]),
    ([5, 3, 9, 2, 7, 4, 1], [20, 3, 18, 16, 28, 64, 64]),
    ([0, 8, 15, 12, 1, 6, 11], [0, 32, 15, 24, 256, 48, 44]),
]


def invoke(module, *args):
    subprocess.run(
        [sys.executable, "-m", module, *args],
        cwd=ROOT, check=True, stdout=subprocess.PIPE,
    )


class VectorTests(unittest.TestCase):
    def test_vectors(self):
        for index, (first, result) in enumerate(CASES, 1):
            with self.subTest(index=index), tempfile.TemporaryDirectory() as d:
                binary = Path(d) / "code.bin"
                output = Path(d) / "memory.xml"
                source = f"examples/vector{index}.asm"
                invoke("src.assembler", source, binary)
                invoke("src.vm", binary, output, "100", "113")
                cells = ET.parse(output).getroot()
                actual = [(int(c.get("address")), int(c.text)) for c in cells]
                expected = list(enumerate(first + result, 100))
                self.assertEqual(actual, expected)
