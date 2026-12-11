from pathlib import Path
import copy

INPUT_PATH = Path(__file__).parent.parent / "input"


class NoOptionsError(Exception):
    pass


def solve(part: int = 1) -> int:
    lines = read_input()
    if part == 1:
        print_time = deduce_traces(lines)
    else:
        parts = [list(s) for s in lines]
        print_time = deduce_and_guess(parts)
    return print_time


def print_sq(parts: list[list[str]]):
    for line in parts:
        print("".join(line))


def deduce_and_guess(parts: list[list[str]]) -> int:
    try:
        while deduce_next(parts):
            pass
    except NoOptionsError:
        return -1

    if check_complete(parts):
        print("completed it mate")
        print_sq(parts)
        return calculate_cost(parts)
    # now we've got no definite moves
    row_ix, col_ix, opts = find_a_candidate(parts)
    if not opts:
        return -1
    for opt in opts:
        copied = copy.deepcopy(parts)
        copied[row_ix][col_ix] = opt
        cost = deduce_and_guess(copied)
        if cost > 0:
            return cost
    return -1


def find_a_candidate(parts: list[list[str]]) -> tuple[int, int, list[str] | None]:
    for rix, r in enumerate(parts):
        for cix, c in enumerate(r):
            if c != ".":
                continue
            n, e, s, w = do_compass_matching(parts, rix, cix, False)
            if [n, e, s, w].count(True) >= 2:
                # nine_sq = [
                #     parts[rix - 1][cix - 1 : cix + 2],
                #     r[cix - 1 : cix + 2],
                #     parts[rix + 1][cix - 1 : cix + 2],
                # ]
                # print_sq(nine_sq)
                # raise ValueError(f"Something's gone wrong at {rix}, {cix}")
                return 0, 0, None  # this square is bad!
            if n:
                return rix, cix, ["|", "J", "L"]
            if s:
                return rix, cix, ["|", "7", "F"]
            if e:
                return rix, cix, ["-", "F", "L"]
            if w:
                return rix, cix, ["-", "7", "J"]
    return 0, 0, None


def check_complete(parts: list[list[str]]) -> bool:
    for r in parts:
        for c in r:
            if c == ".":
                return False
    return True


def deduce_traces(lines: list[str]) -> int:
    parts = [list(s) for s in lines]

    i = 0
    while deduce_next(parts):
        print(f"iteration {i}")
        i += 1
        pass

    return calculate_cost(parts)


def calculate_cost(parts: list[list[str]]) -> int:
    # hmm got the print times thing completely wrong. it includes ones we don't print..
    costs = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
    running_total = 0
    for rix, row in enumerate(parts):
        for cix, c in enumerate(row):
            cost = costs.get(c, 0)
            multiplier = 1 + rix + (1000 * cix)
            item = cost * multiplier
            running_total += item

    return running_total


def deduce_next(parts: list[list[str]]) -> bool:
    found_any = False
    for row_ix, row in enumerate(parts):
        for col_ix, col in enumerate(row):
            if col != ".":
                continue
            valid_neighbours = []
            north, east, south, west = do_compass_matching(parts, row_ix, col_ix, True)
            if [north, east, south, west].count(True) > 2:
                north, east, south, west = do_compass_matching(
                    parts, row_ix, col_ix, False
                )
                if [north, east, south, west].count(True) != 2:
                    continue
            trace, trace_cost = map_trace(north, east, south, west)
            row[col_ix] = trace

            found_any = True
    return found_any


def do_compass_matching(
    parts: list[list[str]], row_ix: int, col_ix: int, include_dots=False
) -> tuple[bool, bool, bool, bool]:
    n_opts = ["|", "F", "7"]
    e_opts = ["-", "7", "J"]
    s_opts = ["|", "J", "L"]
    w_opts = ["-", "L", "F"]
    if include_dots:
        for opts in [n_opts, e_opts, s_opts, w_opts]:
            opts.append(".")

    north = row_ix > 0 and parts[row_ix - 1][col_ix] in n_opts
    east = col_ix + 1 < len(parts[row_ix]) and parts[row_ix][col_ix + 1] in e_opts
    south = row_ix + 1 < len(parts) and parts[row_ix + 1][col_ix] in s_opts
    west = col_ix > 0 and parts[row_ix][col_ix - 1] in w_opts
    return (north, east, south, west)


def map_trace(n: bool, e: bool, s: bool, w: bool) -> tuple[str, int]:
    if n and s and not e and not w:
        return "|", 2
    if not n and not s and e and w:
        return "-", 3
    if n and not s and e and not w:
        return "L", 11
    if n and not s and not e and w:
        return "J", 13
    if not n and s and e and not w:
        return "F", 5
    if not n and s and not e and w:
        return "7", 7
    raise NoOptionsError()


def main() -> None:
    print(f"Part One: {solve()}")
    print(f"Part Two: {solve(part=2)}")


def read_input() -> list[str]:
    return INPUT_PATH.read_text().strip().splitlines()


if __name__ == "__main__":
    main()
