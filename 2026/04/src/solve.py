from pathlib import Path

INPUT_PATH = Path(__file__).parent.parent / "input"


def solve(part: int = 1) -> int:
    lines = read_input()
    if part == 2:
        line = "".join(lines)
        lines = [line]
    answers = [solve_line(line) for line in lines]
    return sum(answers)


def solve_line(line: str) -> int:
    map = count_instructions(line)
    instructions = len(map)
    has_wild = "?" in map

    # hack 1: any line with <=1 instructions is just 1
    if instructions == 1 or (instructions == 2 and has_wild):
        print(f"{line} -> 1 (hack)")
        return 1

    # we're looking for the shortest sequence, that repeats to complete.
    for ix, _ in enumerate(line):
        seq_len = ix + 1
        seq = line[:seq_len]
        rest = line[seq_len:]
        # if not has_wild and seq_repeat == line:
        #     print("MATCH")
        #     return seq_len
        # print("No match")
        # if has_wild and check_match(seq_repeat, line):
        #     return seq_len
        if check_match(list(seq), list(rest)):
            print(f"{line} -> {seq_len} using sequence {seq}")
            return seq_len
    raise ValueError("We should never get here")


def check_match(seq: list[str], rest: list[str]) -> bool:
    seq_len = len(seq)

    for ix, c in enumerate(rest):
        # we pick off our seq, modulo so we loop
        seq_pick_ix = ix % seq_len
        seq_c = seq[seq_pick_ix]

        # print(f"Trying {seq_c} against {c}")
        # if they match, whatever they are, continue
        if seq_c == c:
            # print("MATCH")
            continue

        # if LHS is wild but RHS is not our wildcard is consumed
        if seq_c == "?":
            # print("CONSUME")
            seq[seq_pick_ix] = c
            continue

        # if RHS is WILD, I don't think we care
        if c == "?":
            # print("WILD")
            continue

        # if non match, neither wild. fail
        # print("FAIL")
        return False
    return True


def count_instructions(line: str) -> dict[str, int]:
    map = {}
    for c in line:
        if c not in map:
            map[c] = 0
        map[c] += 1
    return map


def main() -> None:
    print(f"Part One: {solve()}")
    print(f"Part Two: {solve(part=2)}")


def read_input() -> list[str]:
    return INPUT_PATH.read_text().strip().splitlines()


if __name__ == "__main__":
    main()
