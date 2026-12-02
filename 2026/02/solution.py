def main(filename: str , waypoints: list[str] | None = None) -> None:
    if waypoints is None:
        waypoints = ["r", "o", "y", "g", "b", "v"]

    distance_lookup = build_distance_lookup(waypoints)

    with open(filename, "r") as f:
        program = f.read().strip()

    travel_distance = calculate_travel_distance(program=program, distance_lookup=distance_lookup)

    print(f"The robot travels a distance of {travel_distance}.")

    priority_map = build_priority_map(waypoints=waypoints)
    optimized_program = optimize_program(program=program, priority_map=priority_map)
    optimized_travel_distance = calculate_travel_distance(program=optimized_program, distance_lookup=distance_lookup)
    print(f"With the optimal program the travel distance is {optimized_travel_distance}.")


def build_distance_lookup(waypoints: list[str]) -> dict[tuple[str, str], int]:
    lookup = {}

    for idx_start, start in enumerate(waypoints):
        for idx_end, end in enumerate(waypoints):
            distance = idx_end - idx_start
            if distance <= 0:
                distance += len(waypoints)

            lookup[(start, end)] = distance

    return lookup


def calculate_travel_distance(program: str, distance_lookup: dict[tuple[str, str], int], starting_point: str = "r") -> int:
    distance = 0

    current_position = starting_point

    for instruction in program:
        distance += distance_lookup[(current_position, instruction)]
        current_position = instruction

    return distance


def build_priority_map(waypoints: list[str]) -> dict[str, list[str]]:
    priority_map = {}

    for idx, waypoint in enumerate(waypoints):
        priority = waypoints[:idx] + waypoints[idx + 1:]
        priority.reverse()
        priority_map[waypoint] = [waypoint] + priority

    return priority_map


def optimize_program(program: str, priority_map: dict[str, list[str]], starting_point: str = "r") -> str:
    unique_waypoints = set(program)
    available_waypoints = {_: program.count(_) for _ in unique_waypoints}

    optimized_program = ""
    current_position = starting_point

    while len(optimized_program) < len(program):
        priority = priority_map[current_position]

        for next_waypoint in priority:
            if next_waypoint not in unique_waypoints:
                continue

            if available_waypoints[next_waypoint] > 0:
                optimized_program += available_waypoints[next_waypoint] * next_waypoint
                available_waypoints[next_waypoint] = 0
                current_position = next_waypoint

                break

    return optimized_program


if __name__ == "__main__":
    main(filename="input.txt")
