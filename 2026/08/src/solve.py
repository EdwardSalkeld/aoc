from pathlib import Path

INPUT_PATH = Path(__file__).parent.parent / "input"


def solve(part: int = 1) -> str:
    lines = read_input()
    seed = lines[0].split()[1]
    start_ix = int(lines[1].split(": ")[1]) - 1

    phrase_len = int(lines[2].split(": ")[1])
    sequence = list(seed)
    iterations = 0
    end_ix = start_ix + phrase_len
    while len(sequence) < end_ix:
        iterations += 1
        apply_step(sequence, iterations)
        # print("".join(sequence))
        if iterations % 10 == 0:
            print(f"{iterations} loops. Short by {end_ix - len(sequence)}")
    return "".join(sequence[start_ix:end_ix])


def apply_step(sequence: list[str], step: int) -> None:
    start = step - 1
    end = start + step
    if step == 1:
        assert start == 0
        assert end == 1
    if step == 2:
        assert start == 1
        assert end == 3
    # print(f"Cutting seq {sequence} from {start} to {end}")
    slice = sequence[start:end]
    new_part = list(reversed(slice))
    # print(f"new part {new_part}")
    # print(f"{''.join(sequence)} + {''.join(new_part)}")
    sequence.extend(new_part)


def main() -> None:
    print(f"Part One: {solve()}")
    # print(f"Part Two: {solve(part=2)}")


def read_input() -> list[str]:
    return INPUT_PATH.read_text().strip().splitlines()


if __name__ == "__main__":
    main()
