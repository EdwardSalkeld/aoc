from pathlib import Path

INPUT_PATH = Path(__file__).parent.parent / "input"


def solve(part: int = 1) -> int:
    lines = read_input()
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
            col_seek_set = set([row_ix + side_length for side_length in side_lengths])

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


def as_matrix(lines: list[str]) -> tuple[list[list[int]], list[list[int]]]:
    m = []
    cols = [[] for x in range(len(lines[0]))]
    for row_ix, line in enumerate(lines):
        coords = [ix for ix, c in filter(lambda x: x[1] == "#", enumerate(line))]
        m.append(coords)
        for coord in coords:
            cols[coord].append(row_ix)

    print(str(m))
    print("...")
    print(str(cols))
    return m, cols


def main() -> None:
    print(f"Part One: {solve()}")
    print(f"Part Two: {solve(part=2)}")


def read_input() -> list[str]:
    return INPUT_PATH.read_text().strip().splitlines()


if __name__ == "__main__":
    main()
