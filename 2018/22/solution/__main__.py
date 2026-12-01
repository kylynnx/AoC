import re

from grid import Grid
from point import Point
from tools import Tool


def main(filename: str) -> None:
    with open(filename) as f:
        depth_str, target_str = f.readlines()

    depth = get_depth(depth_str)
    target = get_target(target_str)

    grid = Grid(depth=depth, target=target)
    risk_value = grid.get_risk_level()
    print(f"The risk value of the smallest rectangle containing the mouth and target is {risk_value}.")

    path_time = grid.find_shortest_path((grid.mouth, Tool.TORCH), (grid.target, Tool.TORCH))
    print(f"It takes {path_time} minutes to get to the target.")


def get_depth(depth_str: str) -> int:
    re_match = re.match(r"depth: (\d+)", depth_str)

    if re_match is None:
        raise ValueError(f"Invalid depth string: {depth_str}")

    return int(re_match.group(1))


def get_target(target_str: str) -> Point:
    re_match = re.match(r"target: (\d+),(\d+)", target_str)

    if re_match is None:
        raise ValueError(f"Invalid target string: {target_str}")

    return Point(x=int(re_match.group(1)), y=int(re_match.group(2)))


if __name__ == "__main__":
    main("../test.txt")
    main("../input.txt")
