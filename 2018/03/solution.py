import re
from collections import defaultdict
from itertools import combinations
from typing import TypedDict


class Rectangle(TypedDict):
    idx: int
    left: int
    width: int
    top: int
    height: int


def main(filename: str) -> None:
    with open(filename, "r") as f:
        rectangles = [get_rectangle(_.strip()) for _ in f.readlines()]

    occupied_coordinates = defaultdict(set)

    for rectangle in rectangles:
        start_x = rectangle["left"]
        end_x = start_x + rectangle["width"]
        start_y = rectangle["top"]
        end_y = start_y + rectangle["height"]
        for x in range(start_x, end_x):
            for y in range(start_y, end_y):
                occupied_coordinates[(x, y)].add(rectangle["idx"])

    overlapping_coordinates = len(
        [_ for _, v in occupied_coordinates.items() if len(v) > 1]
    )

    print(f"The given claims overlap in {overlapping_coordinates} square inches.")

    overlapping_rectangles = defaultdict(set)
    for coordinate, overlaps in occupied_coordinates.items():
        if len(overlaps) == 1:
            continue

        for r1, r2 in combinations(overlaps, 2):
            overlapping_rectangles[r1].add(r2)
            overlapping_rectangles[r2].add(r1)

    ids = [_["idx"] for _ in rectangles]
    non_overlapping_id = [_ for _ in ids if _ not in overlapping_rectangles][0]
    print(f"The only claim that does not overlap with any other is ID {non_overlapping_id}.")


def get_rectangle(rectangle_description: str) -> Rectangle:
    re_match = re.match(r"#([0-9]+) @ ([0-9]+),([0-9]+): ([0-9]+)x([0-9]+)", rectangle_description)

    if re_match is None:
        raise ValueError("Invalid rectangle description")

    return Rectangle(
        idx=int(re_match.group(1)),
        left=int(re_match.group(2)),
        top=int(re_match.group(3)),
        width=int(re_match.group(4)),
        height=int(re_match.group(5))
    )


if __name__ == "__main__":
    main("test.txt")
    main("input.txt")
