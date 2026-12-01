from itertools import count, product
from string import ascii_uppercase
from typing import Generator

from boundaries import get_unbound_coordinates, get_bounding_box
from grid import Grid
from named_point import NamedPoint
from region import Region


def main(filename: str, max_distance: int) -> None:
    names = name_generator()
    with open(filename) as f:
        coordinates = [NamedPoint(*_.strip().split(","), name=next(names)) for _ in f.readlines()]

    unbound_coordinates = get_unbound_coordinates(coordinates)
    grid = Grid(*get_bounding_box(coordinates), seeds=coordinates, unbounded=unbound_coordinates)
    grid.flood_fill()
    print(f"The largest non-infinite area has size {grid.max_area}.")

    center_x = sum(_.x for _ in coordinates) // len(coordinates)
    center_y = sum(_.y for _ in coordinates) // len(coordinates)
    region = Region(
        center=NamedPoint(
            name="center",
            x=center_x,
            y=center_y
        ),
        coordinates=coordinates,
        max_distance=max_distance
    )
    region.grow()
    print(f"The region has size {region.area}.")


def name_generator() -> Generator[str, None, None]:
    for size in count(1):
        for s in product(ascii_uppercase, repeat=size):
            yield "".join(s)


if __name__ == "__main__":
    main("../test.txt", max_distance=32)
    main("../input.txt", max_distance=10000)
