class Point:
    def __init__(self, x: int, y: int, z: int) -> None:
        self.x = x
        self.y = y
        self.z = z

    def __lt__(self, other: Point) -> bool:
        if not isinstance(other, Point):
            return NotImplemented

        return self.x < other.x and self.y < other.y and self.z < other.z


class Cuboid:
    def __init__(self, bottom_left: Point, top_right: Point) -> None:
        self.bottom_left = bottom_left
        self.top_right = top_right

    def __bool__(self) -> bool:
        return self.bottom_left < self.top_right

    @property
    def volume(self) -> int:
        return (
                (self.top_right.x - self.bottom_left.x)
                * (self.top_right.y - self.bottom_left.y)
                * (self.top_right.z - self.bottom_left.z)
        )

    def get_overlap(self, other: Cuboid) -> Cuboid | None:
        overlap = Cuboid(
            bottom_left=Point(
                x=max(self.bottom_left.x, other.bottom_left.x),
                y=max(self.bottom_left.y, other.bottom_left.y),
                z=max(self.bottom_left.z, other.bottom_left.z)
            ),
            top_right=Point(
                x=min(self.top_right.x, other.top_right.x),
                y=min(self.top_right.y, other.top_right.y),
                z=min(self.top_right.z, other.top_right.z)
            )
        )

        if overlap:
            return overlap

        return None
