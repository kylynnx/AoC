def main(filename: str) -> None:
    with open(filename) as f:
        measurements = [int(_) for _ in f.readlines()]

    increasing_raw_measurements = count_increasing_measurements(measurements)
    print(f"In the raw data the measurements {increasing_raw_measurements} times.")

    sliding_window_data = generate_sliding_window(measurements, length=3)
    increasing_sliding_window_measurements = count_increasing_measurements(sliding_window_data)
    print(f"The sliding window data increases {increasing_sliding_window_measurements} times.")


def count_increasing_measurements(measurements: list[int]) -> int:
    previous, measurements = measurements[0], measurements[1:]
    increasing_measurements = 0
    for measurement in measurements:
        if measurement > previous:
            increasing_measurements += 1
        previous = measurement

    return increasing_measurements


def generate_sliding_window(measurements: list[int], length: int) -> list[int]:
    if len(measurements) < length:
        return []

    return [sum(measurements[_: _ + length]) for _ in range(len(measurements) - length + 1)]


if __name__ == "__main__":
    main("test.txt")
    main("input.txt")
