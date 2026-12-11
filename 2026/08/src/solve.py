from pathlib import Path

INPUT_PATH = Path(__file__).parent.parent / "input"


def solve(part: int = 1) -> str:
    lines = read_input()
    seed = lines[0].split()[1]
    start_ix = int(lines[1].split(": ")[1]) - 1

    if part == 2:
        start_ix += 100000000000000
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
        if part == 2 and iterations == 100:
            with open("str.dump", "w") as f:
                f.write("".join(sequence))
            raise ValueError("Dumped str")
            # if check_for_repetition(sequence):
            #     raise ValueError(f"Found rep at {iterations}")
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


def check_for_repetition(seq: list[str]) -> bool:
    for part_len in range(int(len(seq) / 2)):
        if part_len == 0:
            continue
        p1 = seq[0:part_len]
        p2 = seq[part_len : 2 * part_len]
        if p1 == p2:
            print(f"FULL: {seq}. PART: {p1}")
            return True
    return False


def main() -> None:
    print(f"Part One: {solve()}")
    print(f"Part Two: {solve(part=2)}")


def read_input() -> list[str]:
    return INPUT_PATH.read_text().strip().splitlines()


if __name__ == "__main__":
    main()
