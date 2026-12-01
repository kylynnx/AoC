from collections.abc import Callable


type Operation = Callable[[dict[str, int]], str]


def min_wrapper(values: dict[str, int]) -> str:
    return min(values, key=lambda _: values[_])


def max_wrapper(values: dict[str, int]) -> str:
    return max(values, key=lambda _: values[_])


def main(filename: str) -> None:
    with open(filename) as f:
        numbers = [line.strip() for line in f.readlines()]

    length = len(numbers[0])

    gamma_rate = get_rate(numbers=numbers, length=length, operation=max_wrapper)
    epsilon_rate = get_rate(numbers=numbers, length=length, operation=min_wrapper)

    power_consumption = gamma_rate * epsilon_rate
    print(f"The power consumption of the submarine is {power_consumption} (ɣ={gamma_rate}, ε={epsilon_rate})")

    oxygen_generator_rating = get_rating(numbers=numbers, operation=max_wrapper, default="1")
    co2_scrubber_rating = get_rating(numbers=numbers, operation=min_wrapper, default="0")
    life_support_rating = oxygen_generator_rating * co2_scrubber_rating
    print(
        f"Its life support rating is {life_support_rating} (0₂={oxygen_generator_rating}, CO₂={co2_scrubber_rating})."
    )


def get_bit(numbers: list[str], position: int, operation: Operation, default: str | None = None) -> str:
    bits = [number[position] for number in numbers]
    bits_count = {_: bits.count(_) for _ in "01"}

    if default is not None and bits_count["0"] == bits_count["1"]:
        return default

    bit = operation(bits_count)
    return bit


def get_rate(numbers: list[str], length: int, operation: Operation) -> int:
    bits = [get_bit(numbers, position=position, operation=operation) for position in range(length)]
    bit_string = "".join(bits)

    return int(bit_string, 2)


def get_rating(numbers: list[str], operation: Operation, default: str) -> int:
    candidates = numbers[:]

    position = 0
    while len(candidates) > 1:
        filter_bit = get_bit(numbers=candidates, position=position, operation=operation, default=default)
        candidates = [_ for _ in candidates if _[position] == filter_bit]
        position += 1

    return int(candidates.pop(), 2)


if __name__ == "__main__":
    main("test.txt")
    main("input.txt")
