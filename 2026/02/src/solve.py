from pathlib import Path

INPUT_PATH = Path(__file__).parent.parent / "input"


def solve(part: int = 1) -> list[int]:
    lines = read_input()
    if part == 2:
        lines = [rearrange(line) for line in lines]
    return [solve_line(line, part) for line in lines]


def solve_line(line: str, part: int) -> int:
    sequence = "roygbv"
    base = len(sequence)
    mapped = {raw: pos for pos, raw in enumerate(sequence)}
    pos = 0
    for c in line:
        target = mapped[c]
        current_pos_base = pos % base
        calc = base - current_pos_base + target
        mod_cal = calc % base
        if mod_cal == 0:
            mod_cal = base
        # print(f"Start {pos} CPB={current_pos_base} T={target} A={mod_cal}")
        pos += mod_cal

    return pos


def rearrange(line: str) -> str:
    built = ""
    for c in "rvbgyo":
        count = line.count(c)
        built += count * c

    return built


def main() -> None:
    print(f"Part One: {solve()}")
    print(f"Part Two: {solve(part=2)}")


def read_input() -> list[str]:
    return INPUT_PATH.read_text().strip().splitlines()


if __name__ == "__main__":
    main()
