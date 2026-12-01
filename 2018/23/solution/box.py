import heapq

from nano_bot import NanoBot
from position import Position


class Box:
    def __init__(self, min_corner: Position, max_corner: Position, size: int) -> None:
        self.min_corner = min_corner
        self.max_corner = max_corner
        self.size = size

    def __contains__(self, item: NanoBot) -> bool:
        distance = 0

        for attr in ["x", "y", "z"]:
            box_min = getattr(self.min_corner, attr)
            box_max = getattr(self.max_corner, attr) - 1

            distance += abs(getattr(item.center, attr) - box_min) + abs(getattr(item.center, attr) - box_max)
            distance -= box_max - box_min

        distance //= 2

        return distance <= item.signal_radius

    def __lt__(self, other: Box):
        return (self.min_corner, self.max_corner) < (other.min_corner, other.max_corner)


def find_optimal_position(bots: list[NanoBot]) -> Position:
    initial_bounding_box = get_bounding_box(bots)

    heap = [(-len(bots), -2 * initial_bounding_box.size, 3 * initial_bounding_box.size, initial_bounding_box)]

    while heap:
        reach, size, distance, box = heapq.heappop(heap)
        if size == -1:
            return box.min_corner

        size //= -2
        for octant in [
            Position(x=0, y=0, z=0),
            Position(x=0, y=0, z=1),
            Position(x=0, y=1, z=0),
            Position(x=1, y=0, z=0),
            Position(x=1, y=1, z=0),
            Position(x=0, y=1, z=1),
            Position(x=1, y=0, z=1),
            Position(x=1, y=1, z=1),
        ]:
            new_min = box.min_corner + (octant * size)
            new_max = new_min + Position(x=size, y=size, z=size)
            new_box = Box(min_corner=new_min, max_corner=new_max, size=size)
            new_reach = sum(_ in new_box for _ in bots)

            heapq.heappush(heap, (-new_reach, -size, abs(new_min), new_box))

    raise ValueError("No optimal position found")


def get_bounding_box(bots: list[NanoBot]) -> Box:
    max_coordinate = max(max(getattr(_.center, coordinate) for _ in bots) for coordinate in ["x", "y", "z"])

    box_size = 1
    while box_size < max_coordinate:
        box_size *= 2

    corner = Position(1, 1, 1)
    return Box(
        min_corner=corner * (box_size * -1),
        max_corner=corner * box_size,
        size=box_size
    )
