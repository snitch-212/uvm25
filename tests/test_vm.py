"""Проверки интерпретатора и XML."""

import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from src.assembler import encode, parse
from src.vm import LIMIT, dump, run

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


def assemble(text):
    return b"".join(map(encode, parse(text)))


def example(name):
    return run(assemble((EXAMPLES / name).read_text(encoding="utf8")))


class MachineTests(unittest.TestCase):
    def test_copy(self):
        memory = example("copy.asm")
        for i, value in enumerate([8, 3, 12]):
            self.assertEqual(memory[10 + i], value)
            self.assertEqual(memory[13 + i], value)

    def test_invalid_code(self):
        for data in (b"x", b"xxxx", b"\x06\x10\0\0",
                     assemble("mem[0]=pop()"),
                     assemble(f"push({LIMIT})\npush(mem[pop()+0])")):
            with self.assertRaises(ValueError):
                run(data)

    def test_xml(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "dump.xml"
            dump({1: 9}, path, 1, 2)
            cells = ET.parse(path).getroot()
            actual = [(c.get("address"), c.text) for c in cells]
            self.assertEqual(actual, [("1", "9"), ("2", "0")])
            with self.assertRaises(ValueError):
                dump({}, path, 2, 1)

    def test_order(self):
        self.assertEqual(example("shift.asm"), {20: 20, 21: 64})

    def test_overflow(self):
        for count, value in [(31, 1 << 31), (32, 0), (999, 0)]:
            code = f"push({count})\npush(3)\nmem[0]=pop()<<pop()"
            self.assertEqual(run(assemble(code)), {0: value})
