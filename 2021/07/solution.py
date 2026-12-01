def main(filename: str) -> None:
    with open(filename) as f:
        positions = [int(_) for _ in f.read().strip().split(",")]

    positions.sort()

    median = positions[len(positions) // 2]
    mean = sum(positions) // len(positions)
    magic_mean = [mean + _ for _ in range(-1, 2)]

    fuel_linear = 0
    fuel_triangular = [0, 0, 0]

    for position in positions:
        fuel_linear += abs(position - median)

        for idx, mean in enumerate(magic_mean):
            base = abs(position - mean)
            fuel_triangular[idx] += base * (base + 1)

    fuel_triangular = min(fuel_triangular)
    fuel_triangular //= 2

    print(f"Aligning the crabs needs {fuel_linear} units of fuel.")
    print(f"With the higher cost aligning needs {fuel_triangular} units of fuel.")


if __name__ == "__main__":
    main("test.txt")
    main("input.txt")
