from numpy import diff
from scipy.special import kn
from pathlib import Path
import time
import math

INPUT_PATH = Path(__file__).parent.parent / "input"


def solve(part: int = 1) -> int:
    lines = read_input()

    # assuming dense, sq grid.
    # count all nodes to all nodes
    node_map = build_node_map(lines)

    squares = find_all_squares(dict(node_map))
    if part == 1:
        return squares.pop()[0][0]

    known = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    if squares.pop()[0][0] == 6:  # TEST MODE
        known = {1: (11, 20), 2: (10, 22), 3: (12, 20)}

    node_map = build_node_map(lines)
    coords = relative_positions(node_map)
    translation_for_1 = (known[1][0] - coords[1][0], known[1][1] - coords[1][1])
    print(str(translation_for_1))

    # relative_to_2 = (coords[2][0] - coords[1][0], coords[2][1] - coords[1][1])
    relative_to_2 = get_relative(coords[1], coords[2])
    print(str(relative_to_2))

    diff_first = known[2][0] - known[1][0]
    diff_second = known[2][1] - known[1][1]

    flip = False
    mask = [1, 1]
    if abs(diff_first) == abs(relative_to_2[0]):
        print("NO FLIP")
        if diff_first != relative_to_2[0]:
            mask[0] = -1
        if diff_second == abs(relative_to_2[1]):
            print("VERIFIED")
    elif abs(diff_first) == abs(relative_to_2[1]):
        print("FLIPPED!")
        if diff_first != relative_to_2[1]:
            mask[0] = -1
        if diff_second == abs(relative_to_2[0]):
            print("VERIFIED FLIP")
            flip = True

    print(
        f"diff_first {diff_first} diff_second {diff_second} = {abs(relative_to_2[1])}"
    )

    k1 = known[1]
    t2 = map_to_place(k1, relative_to_2, mask, flip)
    if t2 == known[2]:
        print("K2 PRED MATCH")
    print(t2)

    relative_to_3 = get_relative(coords[1], coords[3])
    t3 = map_to_place(k1, relative_to_3, mask, flip)
    if t3 == known[3]:
        print("K3 pred match")
    relative_to_2026 = get_relative(coords[1], coords[2026])
    t2026 = map_to_place(k1, relative_to_2026, mask, flip)
    return t2026


def get_relative(c_from, c_to):
    return (c_to[0] - c_from[0], c_to[1] - c_from[1])


def map_to_place(
    start: tuple[int, int], distance: tuple[int, int], mask: list[int], flip: bool
) -> tuple[int, int]:
    if flip:
        return (start[0] + (mask[0] * distance[1]), start[1] + distance[0])
    return (start[0] + (mask[0] * distance[0]), start[1] + distance[1])


def relative_positions(node_map: dict[int, set[int]]) -> dict[int, tuple[int, int]]:
    print("Relative postions")
    row_length = math.sqrt(len(node_map))
    processed = set()
    rows = []
    corners = [x for x in node_map if len(node_map[x]) == 2]
    # pick any corner. this is all about relative_positions
    corner = corners.pop()
    row = []
    row.append(corner)
    processed.add(corner)

    # pick any next node
    # read along until we hit a corner
    edge_nodes = {x for x in node_map if len(node_map[x]) <= 3}  # include corner
    next_nodes = node_map[corner].intersection(edge_nodes) - processed

    while len(row) < row_length:
        next_node = next_nodes.pop()
        edge_nodes.discard(next_node)
        # print(f"next node = {next_node} (top) - edge={edge_nodes}")
        row.append(next_node)
        processed.add(next_node)
        next_nodes = node_map[next_node].intersection(edge_nodes) - processed
    rows.append(row)
    # print(str(row))

    # now we have one row, we just work along it
    while len(rows) < len(rows[0]):  # its a square!
        prev_row = rows[-1]
        row = []
        for item in prev_row:
            # if we point at it and its not been processed, it must be in this row
            pointers = node_map[item]
            remaining = pointers - processed
            # print(f"On {item}. Pointers = {pointers} remaining = {remaining}")
            next_node = remaining.pop()
            # print(f"next node = {next_node} (row {len(rows)})")
            row.append(next_node)
            processed.add(next_node)

        rows.append(row)

    coords = {}
    for cur_y, row in enumerate(rows):
        for cur_x, node in enumerate(row):
            coords[node] = (cur_x, cur_y)
    # print(str(coords))
    return coords


def construct_sides(
    sq: tuple[list[int], list[int]], node_map: dict[int, set[int]]
) -> list[list[int]]:
    sides = []

    iteration = 0

    edge_nodes = set(sq[1])
    corner_nodes = set(sq[0])
    print(str(corner_nodes))
    print(str(edge_nodes))
    # pick any old corner.
    corner = corner_nodes.pop()
    corner_nodes.add(corner)
    while len(corner_nodes) > 0:
        side = []
        # pick any direction we have left
        current = corner
        while current is not None:
            # time.sleep(1)
            iteration += 1
            print(f"I = {iteration}. Now on corner = {corner} node {current}")
            edge_nodes.discard(current)
            side.append(current)
            prev = current
            current = next(filter(lambda x: x in edge_nodes, node_map[current]), None)
        # no next side node, so grab a corner
        current = next(filter(lambda x: x in corner_nodes, node_map[prev]))
        side.append(current)
        sides.append(side)
        corner_nodes.remove(current)
        corner = current
    return sides


def find_all_squares(node_map: dict[int, set[int]]):
    squares = []
    while len(node_map) > 1:
        # find and strip the outer layer
        corner_nodes, edge_nodes = find_outer_nodes(node_map)
        outer_nodes = corner_nodes + edge_nodes
        for outer_node in outer_nodes:
            conns_onwards = set(node_map.pop(outer_node))
            conns_onwards = list(conns_onwards - set(outer_nodes))
            for onwards in conns_onwards:
                node_map[onwards].remove(outer_node)
        squares.append((corner_nodes, edge_nodes))
    middle = next(iter(node_map.keys()))
    squares.append(([middle], []))
    return squares


def find_outer_nodes(map: dict[int, set[int]]) -> tuple[list[int], list[int]]:
    corner_nodes = []
    edge_nodes = []
    for key, val in map.items():
        if len(val) == 3:
            edge_nodes.append(key)
        elif len(val) == 2:
            corner_nodes.append(key)
    return corner_nodes, edge_nodes


def build_node_map(lines: list[str]) -> dict[int, set[int]]:
    map = {}
    for line in lines:
        src_str, target = line.split("-")
        src = int(src_str)
        targets = [int(t) for t in target.split(",")]
        map.setdefault(src, set())
        for t in targets:
            map[src].add(t)
            map.setdefault(t, set())
            map[t].add(src)
    return map


def main() -> None:
    print(f"Part One: {solve()}")
    print(f"Part Two: {solve(part=2)}")


def read_input() -> list[str]:
    return INPUT_PATH.read_text().strip().splitlines()


if __name__ == "__main__":
    main()
