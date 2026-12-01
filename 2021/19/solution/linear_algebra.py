from itertools import permutations
from math import sqrt
from typing import Callable


type CoordinateMapping = Callable[[Coordinate], Coordinate]


class Coordinate:
    def __init__(self, x: int, y: int, z: int) -> None:
        self._x = x
        self._y = y
        self._z = z

    @property
    def x(self) -> int:
        return self._x

    @property
    def y(self) -> int:
        return self._y

    @property
    def z(self) -> int:
        return self._z

    @property
    def supremum_norm(self) -> int:
        return max(abs(self._x), abs(self._y), abs(self._z))

    def __str__(self) -> str:
        return f"{self._x},{self._y},{self._z}"

    def __repr__(self) -> str:
        return f"({self})"

    def __add__(self, other: Coordinate) -> Coordinate:
        return Coordinate(self._x + other.x, self._y + other.y, self._z + other.z)

    def __sub__(self, other: Coordinate) -> Coordinate:
        return Coordinate(self._x - other.x, self._y - other.y, self._z - other.z)

    def __abs__(self) -> float | int:
        return sqrt(self._x ** 2 + self._y ** 2 + self._z ** 2)

    def __eq__(self, value: object) -> bool:
        if not isinstance(value, Coordinate):
            return False

        return self._x == value.x and self._y == value.y and self._z == value.z

    def __hash__(self) -> int:
        return hash((self._x, self._y, self._z))

    def dot(self, other: Coordinate) -> int:
        return self._x * other.x + self._y * other.y + self._z * other.z

    def cross(self, other: Coordinate) -> Coordinate:
        return Coordinate(
            x=self._y * other.z - self._z * other.y,
            y=self._z * other.x - self._x * other.z,
            z=self._x * other.y - self._y * other.x
        )

    def manhattan_distance(self, other: Coordinate) -> int:
        return abs(self._x - other.x) + abs(self._y - other.y) + abs(self._z - other.z)


class Isometry:
    def __init__(self, relation: CoordinateMapping) -> None:
        self._relation = relation

    def apply(self, coordinate: Coordinate) -> Coordinate:
        return self._relation(coordinate)


class Transformation:
    def __init__(self, isometry: Isometry, offset: Coordinate) -> None:
        self._isometry = isometry
        self._offset = offset

    @property
    def offset(self) -> Coordinate:
        return self._offset

    def apply(self, coordinate: Coordinate) -> Coordinate:
        return self._isometry.apply(coordinate) + self._offset


def _relation_conserves_handedness_builder() -> Callable[[CoordinateMapping], bool]:
    base_x = Coordinate(1, 0, 0)
    base_y = Coordinate(0, 1, 0)
    base_z = Coordinate(0, 0, 1)

    def _check(relation: CoordinateMapping) -> bool:
        image_x = relation(base_x)
        image_y = relation(base_y)
        image_z = relation(base_z)

        return image_x.cross(image_y).dot(image_z) == 1

    return _check


_relation_conserves_handedness = _relation_conserves_handedness_builder()


def _transformation_function_builder(axes: tuple[str, str, str], weights: tuple[int, int, int]) -> CoordinateMapping:
    x, y, z = axes
    w_x, w_y, w_z = weights

    def _transform(coordinate: Coordinate) -> Coordinate:
        return Coordinate(
            x=getattr(coordinate, x) * w_x,
            y=getattr(coordinate, y) * w_y,
            z=getattr(coordinate, z) * w_z,
        )

    return _transform


def isometries_builder() -> list[Isometry]:
    _transformations = []

    for axes in permutations("xyz"):
        for weights in range(0, 8):
            weights, bin_x = divmod(weights, 2)
            weights, bin_y = divmod(weights, 2)
            _, bin_z = divmod(weights, 2)
            weight_x = -1 if bin_x else 1
            weight_y = -1 if bin_y else 1
            weight_z = -1 if bin_z else 1
            weights = (weight_x, weight_y, weight_z)

            _relation = _transformation_function_builder(axes=axes, weights=weights)
            if _relation_conserves_handedness(_relation):
                _transformations.append(Isometry(relation=_relation))

    return _transformations
