from pathlib import Path
import math
import time

INPUT_PATH = Path(__file__).parent.parent / "input"


def solve(part: int = 1) -> int:
    lines = read_input()
    regions = parse(lines)

    r_steps = []
    for region in regions:
        bots_steps = 0
        for bot in region.bots:
            steps = bot.explore(region.map)
            print(f"Stps = {steps}")
            bots_steps += steps
        print("region steps = {bots_steps}")
        r_steps.append(bots_steps)
    final = math.prod(r_steps)
    return final


type Map = list[list[str]]


class Robot:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def explore(self, map: Map):
        iterations = 0
        markers = {(self.x, self.y)}
        while iterations < 1000:
            iterations += 1
            # gather all possible directions
            new_markers = set()
            for marker in markers:
                # print(f"I'm at {marker[0]}, {marker[1]}")
                opts = [
                    (marker[0], marker[1]),
                    (marker[0], marker[1] - 1),
                    (marker[0], marker[1] + 1),
                    (marker[0] + 1, marker[1]),
                    (marker[0] - 1, marker[1]),
                ]
                vals = [map[o[1]][o[0]] for o in opts]
                if "S" in vals:
                    return iterations
                for opt, val in zip(opts, vals, strict=True):
                    if val == ".":
                        new_markers.add(opt)
                        map[opt[1]][opt[0]] = "@"
            markers = new_markers

            print(f"iteration {iterations}")
            # for row in map:
            #     print("".join(row))
            # time.sleep(1)

            # advance one in each


class Region:
    def __init__(self):
        self.map: Map = []
        self.bots: list[Robot] = []

    def print(self):
        for row in self.map:
            print("".join(row))


def parse(lines: list[str]) -> list[Region]:
    regions = []
    region = Region()
    for line in lines:
        if not line:
            regions.append(region)
            region = Region()
            continue
        region.map.append(list(line))
        for ix, c in enumerate(line):
            if c == "@":
                robot = Robot(ix, len(region.map) - 1)
                region.bots.append(robot)
    regions.append(region)
    return regions


def main() -> None:
    print(f"Part One: {solve()}")
    print(f"Part Two: {solve(part=2)}")


def read_input() -> list[str]:
    return INPUT_PATH.read_text().strip().splitlines()


if __name__ == "__main__":
    main()
