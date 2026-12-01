from typing import Callable

from named_point import Point, NamedPoint


def check_boundary(coordinate: NamedPoint, coordinates: list[NamedPoint], boundary: Callable[[Point], bool]) -> bool:
    is_bound = False

    for point in coordinates:
        if point.name == coordinate.name:
            continue

        diff = point - coordinate

        if boundary(diff):
            is_bound = True
            break

    return is_bound


def check_left(point: Point) -> bool:
    return point.x < 0 and abs(point.x) >= abs(point.y)


def check_right(point: Point) -> bool:
    return point.x > 0 and point.x >= abs(point.y)


def check_top(point: Point) -> bool:
    return point.y > 0 and point.y >= abs(point.x)


def check_bottom(point: Point) -> bool:
    return point.y < 0 and abs(point.y) >= abs(point.x)


def get_unbound_coordinates(coordinates: list[NamedPoint]) -> set[str]:
    unbound_coordinates = set()

    for coordinate in coordinates:
        for boundary in [check_left, check_right, check_top, check_bottom]:
            is_bound = check_boundary(coordinate=coordinate, coordinates=coordinates, boundary=boundary)

            if not is_bound:
                break

        if not is_bound:
            unbound_coordinates.add(coordinate.name)

    return unbound_coordinates


def get_bounding_box(coordinates: list[Point]) -> tuple[int, int, int, int]:
    max_x = max(_.x for _ in coordinates)
    min_x = min(_.x for _ in coordinates)
    max_y = max(_.y for _ in coordinates)
    min_y = min(_.y for _ in coordinates)

    return min_x, max_x, min_y, max_y
