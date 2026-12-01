import math
from pathlib import Path

INPUT_PATH = Path(__file__).parent.parent / "input"


def solve(part: int = 1) -> int:
    lines = read_input()
    most_common = find_most_commonm(lines, part)
    # print(str(most_common))
    return math.prod(most_common)


def find_most_commonm(items: list[str], part: int) -> list[int]:
    maps = {}
    for item in items:
        current = maps.get(item)
        if not current:
            current = []
            maps[item] = current
        current.append(int(item))

    rev = part == 1
    sorted_maps = sorted(maps.values(), reverse=rev, key=lambda val: len(val))
    # print(str(maps))
    # print(str(sorted_maps))
    return [sorted_maps[0][0], sorted_maps[1][0], sorted_maps[2][0]]


def main() -> None:
    print(f"Part One: {solve()}")
    print(f"Part Two: {solve(part=2)}")


def read_input() -> list[str]:
    return INPUT_PATH.read_text().strip().splitlines()


if __name__ == "__main__":
    main()
