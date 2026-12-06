from pathlib import Path

INPUT_PATH = Path(__file__).parent.parent / "input"


def solve(part: int = 1) -> int:
    lines = read_input()

    # assuming dense, sq grid.
    # count all nodes to all nodes
    node_map = build_node_map(lines)

    while len(node_map) > 1:
        # find and strip the outer layer
        outer_nodes = find_outer_nodes(node_map)
        for outer_node in outer_nodes:
            conns_onwards = set(node_map.pop(outer_node))
            conns_onwards = list(conns_onwards - set(outer_nodes))
            for onwards in conns_onwards:
                node_map[onwards].remove(outer_node)

        print(f"Nodes in map = {node_map.keys()}")

    return next(iter(node_map.keys()))


def find_outer_nodes(map: dict[int, set[int]]) -> list[int]:
    outer_nodes = []
    for key, val in map.items():
        if len(val) <= 2:
            outer_nodes.append(key)
    return outer_nodes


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
