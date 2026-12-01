from sensor_array import SensorArray


def main(filename: str, y: int, upper_bound: int) -> None:
    sensor_array = SensorArray(filename)
    forbidden_position_count = sensor_array.count_forbidden_beacon_positions(y=y)
    print(f"In row {y} there is {forbidden_position_count} positions where no beacon can sit.")

    beacon_x, beacon_y = sensor_array.find_allowed_beacon_coordinates(lower_bound=0, upper_bound=upper_bound)
    print(f"The tuning frequency is {beacon_x * 4000000 + beacon_y}.")


if __name__ == "__main__":
    main("../test.txt", 10, 20)
    main("../input.txt", 2000000, 4000000)
