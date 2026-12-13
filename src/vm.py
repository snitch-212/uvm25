"""Исполнение кода УВМ и выгрузка диапазона памяти в XML."""

import argparse
from pathlib import Path

from .assembler import (
    OP_BITS, PUSH, READ, SHIFT, SIZE, STORE, WIDTH, Instruction,
)

WORD_BITS = 32
WORD_MASK = (1 << WORD_BITS) - 1
LIMIT = 1 << WIDTH[STORE]
MASK = (1 << OP_BITS) - 1


def decode(chunk):
    """Отделить код операции и проверить резервные биты."""
    if len(chunk) != SIZE:
        raise ValueError("неполная команда")
    word = int.from_bytes(chunk, "little")
    a, b = word & MASK, word >> OP_BITS
    if a not in WIDTH or b >= 1 << WIDTH[a]:
        raise ValueError("неверный код или ненулевые резервные биты")
    return Instruction(a, b)


def check_address(address):
    if not 0 <= address < LIMIT:
        raise ValueError("адрес за пределами памяти")


def execute(command, stack, memory):
    """Выполнить одну команду в текущем состоянии машины."""
    a, b = command
    if a == PUSH:
        stack.append(b)
    elif a == READ:
        address = stack.pop() + b
        check_address(address)
        stack.append(memory.get(address, 0))
    elif a == STORE:
        memory[b] = stack.pop()
    elif a == SHIFT:
        value, count = stack.pop(), stack.pop()
        memory[b] = (value << count) & WORD_MASK if count < WORD_BITS else 0


def run(code):
    """Исполнить команды по порядку, начиная с пустого стека."""
    stack, memory = [], {}
    for pc in range(0, len(code), SIZE):
        try:
            execute(decode(code[pc:pc + SIZE]), stack, memory)
        except IndexError as error:
            raise ValueError(f"байт {pc}: стек пуст") from error
        except ValueError as error:
            raise ValueError(f"байт {pc}: {error}") from error
    return memory


def dump(memory, path, start, end):
    """Выгрузить ячейки от start до end включительно."""
    check_address(start)
    check_address(end)
    if start > end:
        raise ValueError("начало диапазона больше конца")
    with path.open("w", encoding="utf8") as file:
        file.write('<?xml version="1.0" encoding="UTF-8"?>\n<memory>\n')
        for address in range(start, end + 1):
            value = memory.get(address, 0)
            file.write(f'  <cell address="{address}">{value}</cell>\n')
        file.write("</memory>\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    parser.add_argument("xml", type=Path)
    parser.add_argument("start", type=int)
    parser.add_argument("end", type=int)
    args = parser.parse_args()
    try:
        if args.binary.resolve() == args.xml.resolve():
            raise ValueError("пути должны отличаться")
        memory = run(args.binary.read_bytes())
        dump(memory, args.xml, args.start, args.end)
    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
