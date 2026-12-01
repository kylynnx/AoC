from cube import Cube, Point


def main(input_file: str) -> None:
    with open(input_file) as f:
        cubes = [Cube(Point(*(int(_) for _ in line.strip().split(",")))) for line in f.readlines()]

    exposed_sides = 0

    for cube in cubes:
        for neighbor in cube.neighbors:
            if neighbor not in cubes:
                exposed_sides += 1

    print(f"The droplet has {exposed_sides} exposed sides.")

    min_x, max_x = min(_.center.x for _ in cubes), max(_.center.x for _ in cubes)
    min_y, max_y = min(_.center.y for _ in cubes), max(_.center.y for _ in cubes)
    min_z, max_z = min(_.center.z for _ in cubes), max(_.center.z for _ in cubes)

    min_outer_space = Cube(Point(min_x - 1, min_y - 1, min_z - 1))
    max_outer_space = Cube(Point(max_x + 1, max_y + 1, max_z + 1))

    exposed_outside = 0
    seen = set()
    queue = [max_outer_space]
    while queue:
        curr_cube = queue.pop(0)
        if curr_cube in cubes:
            exposed_outside += 1
            continue

        if curr_cube not in seen:
            seen.add(curr_cube)
            for n in curr_cube.neighbors:
                if min_outer_space <= n <= max_outer_space:
                    queue.append(n)

    print(f"Excluding air inclusions only {exposed_outside} sides are exposed.")


if __name__ == "__main__":
    main("../test.txt")
    main("../input.txt")
