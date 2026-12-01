import re


def main(filename: str) -> None:
    x_min, x_max, y_min, y_max = read_target_area(filename)

    max_height = determine_max_height(y_min)
    print(f"The maximal height reached is {max_height}.")

    valid_y_velocities = calculate_valid_y_velocities(y_min, y_max)
    valid_x_velocities = calculate_valid_x_velocities(x_min, x_max)
    valid_velocities = combine_x_y(x_velocities=valid_x_velocities, y_velocities=valid_y_velocities)
    print(f"There are {len(valid_velocities)} valid initial velocities to hit the target area.")


def read_target_area(filename: str) -> tuple[int, int, int, int]:
    with open(filename) as f:
        content = f.read()

    re_match = re.match(r"target area: x=(-?\d+)..(-?\d+), y=(-\d+)..(-\d+)", content)

    if re_match is None:
        raise ValueError(f"Invalid file content: {content}")

    return int(re_match.group(1)), int(re_match.group(2)), int(re_match.group(3)), int(re_match.group(4))


def determine_max_height(y_min: int) -> int:
    """
    A probe launched at y-velocity v = +v_0, will at some point reach the x-axis again with velocity v = -v_0. It's
    previous height is given by the sum of all integers smaller than v_0, as it is being slowed down by one unit every
    increment.

    For the probe to be in the target area at the next step after returning to the axis, the velocity can be the minimal
    y value at most. Note that gravity acts after applying the velocity to the position. It follows that
    v_0 = abs(y_min) - 1.

    Finally, the previous height is given by the well-known triangular numbers: S_n = n * (n + 1) / 2.
    """
    return y_min * (y_min + 1) // 2


def calculate_valid_y_velocities(y_min: int, y_max: int) -> dict[int, set[int]]:
    v_min = y_min
    v_max = abs(y_min)
    valid_velocities = {}

    for velocity in range(v_min, v_max + 1):
        times = calculate_valid_y_times(velocity=velocity, y_min=y_min, y_max=y_max)
        if times:
            valid_velocities[velocity] = times

    return valid_velocities


def calculate_valid_y_times(velocity: int, y_min: int, y_max: int) -> set[int]:
    times = set()
    time = 0
    position = 0

    while position > y_max:
        position += velocity
        time += 1
        velocity -= 1

    while position >= y_min:
        times.add(time)
        position += velocity
        time += 1
        velocity -= 1

    return times


def calculate_valid_x_velocities(x_min: int, x_max: int) -> dict[int, int | set[int]]:
    velocities = {}

    for velocity in range(x_max + 1):
        times = calculate_valid_x_times(velocity=velocity, x_min=x_min, x_max=x_max)
        if times:
            velocities[velocity] = times

    return velocities


def calculate_valid_x_times(velocity: int, x_min: int, x_max: int) -> int | set[int]:
    position = 0
    time = 0
    times = set()

    while position < x_max and ((velocity == 0 and position >= x_min) or velocity != 0):
        position, velocity = step_x(position=position, velocity=velocity)
        time += 1

        if x_min <= position <= x_max:
            times.add(time)

            if velocity == 0:
                return min(times)

    return times


def step_x(velocity: int, position: int) -> tuple[int, int]:
    position += velocity

    if velocity > 0:
        return position, velocity - 1

    return position, velocity


def combine_x_y(x_velocities: dict[int, set[int] | int], y_velocities: dict[int, set[int]]) -> set[tuple[int, int]]:
    velocities = set()

    for v_x, times_x in x_velocities.items():
        for v_y, times_y in y_velocities.items():
            if isinstance(times_x, int):
                if times_x <= max(times_y):
                    velocities.add((v_x, v_y))
            elif times_y.intersection(times_x):
                velocities.add((v_x, v_y))

    return velocities


if __name__ == "__main__":
    main("test.txt")
    main("input.txt")
