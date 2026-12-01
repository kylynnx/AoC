from math import lcm

from blizzard_map import BlizzardMap


def find_path(blizzard_map: BlizzardMap, start: complex, target: complex, start_time: int = 0) -> int:
    queue = [(start_time, start)]
    visited = set()
    state_count = lcm(blizzard_map.dim_x, blizzard_map.dim_y)

    while queue:
        time, position = queue.pop(0)

        if (position, time % state_count) in visited:
            continue

        visited.add((position, time % state_count))

        for direction in [1j, -1j, 1, -1]:
            new_position = position + direction
            if new_position == target:
                return time + 1 - start_time

            if new_position.real < 0 or new_position.real >= blizzard_map.dim_x:
                continue

            if new_position.imag < 0 or new_position.imag >= blizzard_map.dim_y:
                continue

            if not blizzard_map.occupied(position=new_position, time=time + 1):
                queue.append((time + 1, new_position))

            if not blizzard_map.occupied(position=position, time=time + 1):
                queue.append((time + 1, position))

    return -1
