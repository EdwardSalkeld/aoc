from pathlib import Path

INPUT_PATH = Path(__file__).parent.parent / "input"


def solve(part: int = 1) -> int:
    lines = read_input()

    # assuming dense, sq grid.
    # count all nodes to all nodes
    node_map = build_node_map(lines)

    while (len(node_map)>1):
        # find and strip the outer layer
        outer_nodes = find_outer_nodes(node_map)
        for outer_node in outer_nodes:
            conns_onwards = node_map.pop(outer_node)
            for conn in conns_onwards:
                if conn not in outer_node:




    return 0


def main() -> None:
    print(f"Part One: {solve()}")
    print(f"Part Two: {solve(part=2)}")


def read_input() -> list[str]:
    return INPUT_PATH.read_text().strip().splitlines()


if __name__ == "__main__":
    main()
