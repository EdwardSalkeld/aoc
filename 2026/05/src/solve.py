from dis import Instruction
import itertools
from pathlib import Path
from typing import Callable

INPUT_PATH = Path(__file__).parent.parent / "input"

type ButtonFn = Callable[[int], int]


class Button:
    fn: ButtonFn
    title: str

    def __init__(self, title: str, fn: ButtonFn):
        self.title = title
        self.fn = fn


def solve(part: int = 1) -> int:
    lines = read_input()
    buttons = parse_buttons(lines[0])
    possible_numbers = {0}
    for btns in combine_buttons(buttons):
        d = 0
        for btn in btns:
            d = btn.fn(d)
        titles = " ".join([btn.title for btn in btns])
        possible_numbers.add(d)

    print(str(possible_numbers))
    return sum(possible_numbers)


def combine_buttons(btns: list[Button]):
    single = [[btn] for btn in btns]
    doubles = itertools.product(btns, btns)
    trebles = itertools.product(btns, btns, btns)
    return itertools.chain(single, doubles, trebles)


def parse_buttons(line: str) -> list[Button]:
    return [Button(x, parse_button(x)) for x in line.split()]


def parse_button(text: str) -> ButtonFn:
    instruction = text[1:-1]
    if instruction.isnumeric():
        return append(instruction)
    elif instruction[0] == "*":
        val = int(instruction[1:])
        return mult(val)
    elif instruction[0] == "/":
        val = int(instruction[1:])
        return div(val)
    elif instruction == "oct":
        return btn_oct
    elif instruction == "bksp":
        return bksp
    else:
        vals = instruction.split("->")
        return repl(vals[0], vals[1])


def append(val: str) -> ButtonFn:
    def inner(input: int) -> int:
        return int(str(input) + val)

    return inner


def mult(val: int) -> ButtonFn:
    def inner(input: int) -> int:
        return val * input

    return inner


def div(val: int) -> ButtonFn:
    def inner(input: int) -> int:
        return int(input / val)

    return inner


def repl(src: str, trgt: str) -> ButtonFn:
    def inner(input: int) -> int:
        return int(str(input).replace(src, trgt))

    return inner


def btn_oct(input: int) -> int:
    return int("".join([x for x in str(oct(input)) if x.isdigit()]))


def bksp(input: int) -> int:
    if input < 10:
        return 0
    return int(input / 10)


def main() -> None:
    print(f"Part One: {solve()}")
    print(f"Part Two: {solve(part=2)}")


def read_input() -> list[str]:
    return INPUT_PATH.read_text().strip().splitlines()


if __name__ == "__main__":
    main()
