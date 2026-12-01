from blizzard_map import BlizzardMap
from path_finder import find_path


def main(input_file: str) -> None:
    with open(input_file) as f:
        start, *lines, end = [_.strip() for _ in f.readlines()]

    blizzard_map = BlizzardMap(lines)

    starting_position = -1j
    target_position = blizzard_map.dim_x - 1 + blizzard_map.dim_y * 1j

    shortest_time = find_path(blizzard_map=blizzard_map, start=starting_position, target=target_position)
    print(f"The shortest trip through the basin takes {shortest_time} minutes.")

    round_trip_time = shortest_time
    round_trip_time += find_path(
        blizzard_map=blizzard_map, start=target_position, target=starting_position, start_time=round_trip_time
    )
    round_trip_time += find_path(
        blizzard_map=blizzard_map, start=starting_position, target=target_position, start_time=round_trip_time
    )
    print(f"The trip to collect the snacks takes {round_trip_time} minutes.")


if __name__ == "__main__":
    main("../test.txt")
    main("../input.txt")
