from pathlib import Path

INPUT_PATH = Path(__file__).parent.parent / "input"


def solve(part: int = 1) -> int:
    lines = read_input()
    grid_aligned = solve1(lines)
    if part == 1:
        return grid_aligned

    return grid_aligned + solve2(lines)


def solve1(lines: list[str]) -> int:
    squares = 0
    row_list, col_list = as_matrix(lines)
    for row_ix, row in enumerate(row_list):
        # print("---OUTER")
        # print(str(row))
        for ix, tl_candidate in enumerate(row):
            # print("---INNER")
            # print(str(tl_candidate))
            # must find every item in rest of row
            row_candidates = row[ix + 1 :]
            # as deltas, for side length
            side_lengths = [
                row_candidate - tl_candidate for row_candidate in row_candidates
            ]
            # so our seek list is
            col_seek_set = {row_ix + side_length for side_length in side_lengths}

            # now we check which exist
            col = set(col_list[tl_candidate])
            bl_candidates = list(col.intersection(col_seek_set))

            # we know we have a top left, top right, bottom left ... can we complete?
            for bl_candidate in bl_candidates:
                # side length is diff from tl
                side_length = bl_candidate - row_ix
                search_item = tl_candidate + side_length
                if search_item in row_list[bl_candidate]:
                    # print("FOUND A SQUARE")
                    # print(f"({row_ix, tl_candidate}) to ({bl_candidate},{search_item})")
                    squares += 1
    return squares


def solve2(lines: list[str]) -> int:
    squares = 0
    row_list, _col_list = as_matrix(lines)
    for toprow_ix, row in enumerate(row_list):
        for _ix, tl_candidate in enumerate(row):
            # any point LOWER than US and to the RIGHT of US is valid
            # print(f"{tl_candidate} on row {toprow_ix}")
            for second_point_row_diff, row_below_us in enumerate(
                row_list[toprow_ix + 1 :]
            ):
                # print("looking in row {second_point_row_diff} below us...")
                # print(str(row_below_us))
                row_candidates = filter(lambda x: x > tl_candidate, row_below_us)
                for c2 in row_candidates:
                    c1pt = (toprow_ix, tl_candidate)
                    c2pt = (toprow_ix + 1 + second_point_row_diff, c2)
                    # print(f"Trying with line from {c1pt} to {c2pt}")

                    # walk around the square
                    c3_expected_col = c2 - second_point_row_diff - 1
                    c3_expected_row = (
                        (c2 - tl_candidate) + toprow_ix + second_point_row_diff + 1
                    )
                    c3pt = (c3_expected_col, c3_expected_row)
                    # print(f"Looking for c3 at {c3pt}")
                    if (
                        c3_expected_row < len(row_list)
                        and c3_expected_col in row_list[c3_expected_row]
                    ):
                        # print("Found it")
                        # found point 3. is there a point four...
                        c4_expected_col = c3_expected_col - (c2 - tl_candidate)
                        c4_expected_row = c3_expected_row - second_point_row_diff - 1
                        c4pt = (c4_expected_row, c4_expected_col)
                        # print(f"is c4 at {c4pt}")
                        if c4_expected_col in row_list[c4_expected_row]:
                            # print("It is!")
                            squares += 1
    return squares


def as_matrix(lines: list[str]) -> tuple[list[list[int]], list[list[int]]]:
    m = []
    cols = [[] for x in range(len(lines[0]))]
    for row_ix, line in enumerate(lines):
        coords = [ix for ix, c in filter(lambda x: x[1] == "#", enumerate(line))]
        m.append(coords)
        for coord in coords:
            cols[coord].append(row_ix)

    # print(str(m))
    # print("...")
    # print(str(cols))
    return m, cols


def main() -> None:
    print(f"Part One: {solve()}")
    print(f"Part Two: {solve(part=2)}")


def read_input() -> list[str]:
    return INPUT_PATH.read_text().strip().splitlines()


if __name__ == "__main__":
    main()
