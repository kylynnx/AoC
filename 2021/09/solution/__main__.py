from math import prod

from height_map import HeightMap


def main(filename: str) -> None:
    height_map = HeightMap(filename)
    print(f"The total risk level is {height_map.risk_level}.")

    basin_sizes = [len(_) for _ in height_map.basins]
    basin_sizes.sort(reverse=True)
    largest_three_basins = basin_sizes[:3]
    basin_size_product = prod(largest_three_basins)

    print(f"The three largest basin sizes are {largest_three_basins}. Their product is {basin_size_product}.")


if __name__ == "__main__":
    main("../test.txt")
    main("../input.txt")
