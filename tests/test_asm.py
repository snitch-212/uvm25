"""Проверки по спецификации варианта 25."""

import unittest
from pathlib import Path

from src.assembler import encode, parse

ROOT = Path(__file__).resolve().parents[1]
SPEC = (ROOT / "examples/spec.asm").read_text(encoding="utf8")


class AssemblyTests(unittest.TestCase):
    def test_fields(self):
        expected = [(10, 898), (6, 29), (5, 719), (0, 368)]
        self.assertEqual(parse(SPEC), expected)

    def test_errors(self):
        for line in ("push(-1)", "push(8388608)", "push(mem[pop()+256])",
                     "mem[2097152]=pop()", "push(1 2)", "bad"):
            with self.assertRaisesRegex(ValueError, "2"):
                parse("# comment\n" + line)

    def test_bytes(self):
        expected = "2a380000 d6010000 f52c0000 00170000"
        data = b"".join(map(encode, parse(SPEC)))
        self.assertEqual(data, bytes.fromhex(expected))
