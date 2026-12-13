"""Перевод алгебраических команд в инструкции УВМ."""

import argparse
import re
from pathlib import Path
from typing import NamedTuple

PUSH, READ, STORE, SHIFT = 10, 6, 5, 0
WIDTH = {PUSH: 23, READ: 8, STORE: 21, SHIFT: 21}
RULES = {
    PUSH: r"push\(([0-9]+)\)",
    READ: r"push\(mem\[pop\(\)\+([0-9]+)\]\)",
    STORE: r"mem\[([0-9]+)\]=pop\(\)",
    SHIFT: r"mem\[([0-9]+)\]=pop\(\)<<pop\(\)",
}


class Instruction(NamedTuple):
    opcode: int
    operand: int


def parse_line(line):
    """Проверить синтаксис и разрядность операнда."""
    if not re.search(r"\d\s+\d|[a-z]\s+[a-z]", line):
        for opcode, rule in RULES.items():
            match = re.fullmatch(rule, "".join(line.split()))
            if match:
                value = int(match[1])
                if value >= 1 << WIDTH[opcode]:
                    raise ValueError("операнд не помещается в поле B")
                return Instruction(opcode, value)
    raise ValueError("неизвестная команда")


def parse(source):
    """Сохранить номер исходной строки в сообщении об ошибке."""
    program = []
    for number, line in enumerate(source.splitlines(), 1):
        code = line.partition("#")[0].strip()
        if code:
            try:
                program.append(parse_line(code))
            except ValueError as error:
                raise ValueError(f"строка {number}: {error}") from error
    return program


SIZE = 4
OP_BITS = 4


def encode(instruction):
    """Записать A в младшие биты, B в следующие биты."""
    a, b = instruction
    return ((b << OP_BITS) | a).to_bytes(SIZE, "little")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--test", action="store_true")
    parser.add_argument("--fields", action="store_true")
    args = parser.parse_args()
    try:
        program = parse(args.source.read_text(encoding="utf-8-sig"))
        if args.source.resolve() == args.output.resolve():
            raise ValueError("пути должны отличаться")
        data = b"".join(map(encode, program))
        args.output.write_bytes(data)
        print(f"{len(data)} bytes")
        if args.test:
            for command in program:
                print(", ".join(f"0x{x:02X}" for x in encode(command)))
        if args.fields:
            for a, b in program:
                print(f"A={a}, B={b}")
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
