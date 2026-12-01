from typing import NamedTuple


class SpaceTimeCoordinate(NamedTuple):
    t: int
    x: int
    y: int
    z: int

    def __add__(self, other: object) -> SpaceTimeCoordinate:
        if not isinstance(other, SpaceTimeCoordinate):
            return NotImplemented

        return SpaceTimeCoordinate(
            t=self.t + other.t,
            x=self.x + other.x,
            y=self.y + other.y,
            z=self.z + other.z
        )

    def __sub__(self, other: object) -> SpaceTimeCoordinate:
        if not isinstance(other, SpaceTimeCoordinate):
            return NotImplemented

        return SpaceTimeCoordinate(
            t=self.t - other.t,
            x=self.x - other.x,
            y=self.y - other.y,
            z=self.z - other.z
        )

    def __abs__(self) -> int:
        return abs(self.t) + abs(self.x) + abs(self.y) + abs(self.z)


def main(filename: str) -> None:
    fixed_points = load_fixed_points(filename)
    constellation_count = calculate_constellation_count(fixed_points)

    print(f"These fixed points form {constellation_count} constellations.")


def load_fixed_points(filename: str) -> list[SpaceTimeCoordinate]:
    with open(filename) as f:
        lines = [[int(_) for _ in line.strip().split(",")] for line in f.readlines()]

    coordinates = [SpaceTimeCoordinate(*_) for _ in lines]

    return coordinates


def calculate_constellation_count(fixed_points: list[SpaceTimeCoordinate]) -> int:
    constellations = []

    for fixed_point in fixed_points:
        new_constellation = [fixed_point]

        matching_constellations = [
            constellation for constellation in constellations
            if any(abs(fixed_point - point) <= 3 for point in constellation)
        ]

        if not matching_constellations:
            constellations.append(new_constellation)
            continue

        constellations = [_ for _ in constellations if _ not in matching_constellations]
        for constellation in matching_constellations:
            new_constellation += constellation

        constellations.append(new_constellation)

    return len(constellations)


if __name__ == "__main__":
    test_cases = [2, 3, 4, 8]

    for expected_constellation_count in test_cases:
        test_points = load_fixed_points(f"./tests/test_{expected_constellation_count}.txt")
        assert calculate_constellation_count(test_points) == expected_constellation_count

    main("input.txt")
