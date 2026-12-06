from collections import defaultdict
from copy import deepcopy
from math import isqrt


def main(filename: str, known_coordinates: dict[int, complex], search_id: int) -> None:
    connections = load_connections(filename)

    center = find_center(deepcopy(connections))
    print(f"The light at the center has ID {center}.")

    grid = build_grid(connections)
    search_coordinates = find_search_coordinates(
        grid=grid, known_coordinates=known_coordinates, search_id=search_id
    )
    
    print(f"Light ID {search_id} is at position '{int(search_coordinates.real)},{int(search_coordinates.imag)}'.")


def build_grid(connections: dict[int, set[int]]) -> dict[int, complex]:
    grid = {}
    dimension = isqrt(len(connections))
    light_ids = set(connections.keys())

    top_left, *corners = [_ for _ in connections if len(connections[_]) == 2]
    grid[top_left] = 0

    left, down = connections[top_left]
    grid[left] = 1
    grid[down] = 1j

    top_right_idx, top_edge = build_edge(
        grid=grid, connections=connections, dimension=dimension - 1, step=1, start=left, corners=corners
    )
    corners.remove(top_right_idx)
    row = [left] + top_edge

    bottom_left_idx, _ = build_edge(
        grid=grid, connections=connections, dimension=dimension - 1, step=1j, start=down, corners=corners
    )
    corners.remove(bottom_left_idx)

    build_edge(
        grid=grid, connections=connections, dimension=dimension, step=1, start=bottom_left_idx, corners=corners
    )
    build_edge(
        grid=grid, connections=connections, dimension=dimension, step=1j, start=top_right_idx, corners=corners
    )

    while light_ids - set(grid.keys()):
        row = build_row(grid=grid, connections=connections, row_above=row, in_step=1, to_step=1j)

    return grid


def build_edge(grid: dict[int, complex], connections: dict[int, set[int]], start: int, dimension: int, step: complex,
               corners: list[int]) -> tuple[int, list[int]]:
    coordinate = grid[start]
    light_id = start
    edge = []

    edges = {_ for _ in connections if len(connections[_]) == 3 and _ not in grid}

    for _ in range(dimension - 2):
        coordinate += step
        light_id = connections[light_id].intersection(edges).pop()
        grid[light_id] = coordinate
        edges.remove(light_id)
        edge.append(light_id)

    coordinate += step
    corner_id = [_ for _ in corners if _ in connections[light_id]][0]
    grid[corner_id] = coordinate

    return corner_id, edge


def build_row(grid: dict[int, complex], connections: dict[int, set[int]], row_above: list[int], in_step: complex,
              to_step: complex) -> list[int]:
    coordinate = grid[row_above[0]] + to_step
    contained_ids = set(grid.keys())
    row = []

    for light_id in row_above:
        unconnected_id = (connections[light_id] - contained_ids).pop()
        grid[unconnected_id] = coordinate

        contained_ids.add(unconnected_id)
        row.append(unconnected_id)

        coordinate += in_step

    return row


def find_search_coordinates(grid: dict[int, complex], known_coordinates: dict[int, complex], search_id: int) -> complex:
    point_ids = list(known_coordinates.keys())

    origin_id, satellite_id, _ = point_ids
    known_origin = known_coordinates[origin_id]
    grid_origin = grid[origin_id]

    known_satellite  = known_coordinates[satellite_id] - known_origin
    grid_satellite = grid[satellite_id] - grid_origin

    # The rotation can only be in steps of 90deg, because the grid needs to land back on itself
    # So all coefficients are +/-1 and the matrix is (anti-) diagonal
    if abs(known_satellite.real) == abs(grid_satellite.real):
        # The matrix is diagonal
        a = known_satellite.real // grid_satellite.real
        d = known_satellite.imag // grid_satellite.imag
        b, c = 0, 0
    else:
        # The matrix has only off diagonals
        a, d = 0, 0
        b = known_satellite.real // grid_satellite.imag
        c = known_satellite.imag // grid_satellite.real

    grid_search_coordinate = grid[search_id] - grid_origin
    search_coordinate = complex(
        a * grid_search_coordinate.real + b * grid_search_coordinate.imag,
        (c * grid_search_coordinate.real + d * grid_search_coordinate.imag)
    )

    search_coordinate += known_origin

    return search_coordinate


def find_center(connections: dict[int, set[int]]) -> int:
    # Finds the center without actually constructing the grid.
    while len(connections) > 1:
        connections = remove_edges(connections)

    return list(connections.keys())[0]


def remove_edges(connections: dict[int, set[int]]) -> dict[int, set[int]]:
    edges = {_ for _ in connections if len(connections[_]) < 4}

    for edge in edges:
        connected = connections[edge]

        for inner in connected:
            if inner in edges:
                continue

            connections[inner].remove(edge)

        del connections[edge]

    return connections


def load_connections(filename: str) -> dict[int, set[int]]:
    with open(filename) as f:
        instructions = [_.strip() for _ in f.readlines()]

    connections = defaultdict(set)

    for instruction in instructions:
        source_id, target_ids = instruction.split("-")

        source_id = int(source_id)
        target_ids = [int(_) for _ in target_ids.split(",")]

        for target_id in target_ids:
            connections[source_id].add(target_id)
            connections[target_id].add(source_id)

    return connections


if __name__ == "__main__":
    main("test.txt", known_coordinates={1: 11 + 20j, 2: 10 + 22j, 3: 12 + 20j}, search_id=7)
    main("input.txt", known_coordinates={1: 47 + 30j, 2: 29 + 59j, 3: 56 + 35j}, search_id=2026)
