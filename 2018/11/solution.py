class Grid:
    def __init__(self, serial_number: int, dimension: int = 300) -> None:
        self.serial_number = serial_number
        self.dimension = dimension

        self._grid = []
        self._summed_area_table = []
        self._calculate_grid()

    def _calculate_grid(self) -> None:
        for y in range(1, self.dimension + 1):
            row = []
            summed_area_row = []
            row_sum = 0
            for x in range(1, self.dimension + 1):
                power_level = calculate_power_level(x=x, y=y, serial_number=self.serial_number)
                row.append(power_level)
                row_sum += power_level
                summed_area_row.append(row_sum)
                if y > 1:
                    summed_area_row[-1] += self._summed_area_table[y - 2][x - 1]

            self._grid.append(row)
            self._summed_area_table.append(summed_area_row)

    def find_max_power_level_square(self, size: int = 3) -> tuple[tuple[int, int], int]:
        max_coordinates = (0, 0)
        max_power_level = 0

        for x in range(1, self.dimension - size + 1):
            for y in range(1, self.dimension - size + 1):
                power_level = self._summed_area_table[y - 1+ size][x - 1 + size] + self._summed_area_table[y - 1][x - 1]
                power_level -= self._summed_area_table[y - 1][x - 1 + size]
                power_level -= self._summed_area_table[y - 1 + size][x - 1]

                if power_level > max_power_level:
                    max_coordinates = (x + 1, y + 1)
                    max_power_level = power_level

        return max_coordinates, max_power_level

    def find_optimal_square(self, min_size: int = 1) -> tuple[tuple[int, int], int, int]:
        optimal_size = 0
        optimal_coordinates = (0, 0)
        optimal_power_level = 0

        for size in range(min_size, self.dimension + 1):
            max_coordinates, max_power_level = self.find_max_power_level_square(size=size)

            if max_power_level > optimal_power_level:
                optimal_size = size
                optimal_coordinates = max_coordinates
                optimal_power_level = max_power_level

        return optimal_coordinates, optimal_power_level, optimal_size


def calculate_power_level(x: int, y: int, serial_number: int) -> int:
    rack_id = x + 10
    power_level = rack_id * y
    power_level += serial_number
    power_level *= rack_id
    power_level = (power_level % 1000) // 100
    power_level -= 5

    return power_level


def main(serial_number: int) -> None:
    grid = Grid(serial_number=serial_number)

    fuel_cell_coordinates, max_power_level = grid.find_max_power_level_square()
    print(f"The square with the maximal power level is at {fuel_cell_coordinates} with power level {max_power_level}.")

    optimal_coordinates, power_level, size = grid.find_optimal_square()
    print(f"The optimal square is at {optimal_coordinates} with a size of {size} and a power level of {power_level}.")


def power_level_tests() -> None:
    power_level_test_cases = [
        (122, 79, 57, -5),
        (217, 196, 39, 0),
        (101, 153, 71, 4),
    ]

    for x, y, serial_number, expected_power_level in power_level_test_cases:
        assert calculate_power_level(x=x, y=y, serial_number=serial_number) == expected_power_level


def max_power_level_tests() -> None:
    max_power_level_square_test_cases = [(42, (21, 61), 30)]
    for serial_number, expected_coordinates, expected_power_level in max_power_level_square_test_cases:
        test_grid = Grid(serial_number=serial_number)

        result_coordinates, result_power_level = test_grid.find_max_power_level_square()

        assert result_coordinates == expected_coordinates
        assert result_power_level == expected_power_level


def optimal_size_tests() -> None:
    optimal_size_test_cases = [
        (18, (90, 269), 113, 16),
        (42, (232, 251), 119, 12),
    ]
    for serial_number, expected_coordinates, expected_power_level, expected_size in optimal_size_test_cases:
        test_grid = Grid(serial_number=serial_number)
        result_coordinates, result_power_level, result_size = test_grid.find_optimal_square()

        assert result_coordinates == expected_coordinates
        assert result_power_level == expected_power_level
        assert result_size == expected_size


def tests() -> None:
    power_level_tests()
    max_power_level_tests()
    optimal_size_tests()


if __name__ == "__main__":
    tests()
    main(serial_number=1718)
