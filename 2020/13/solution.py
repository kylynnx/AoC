from math import prod, log
from num2words import num2words


def main(filename: str) -> None:
    with open(filename) as f:
        earliest_departure, raw_bus_ids = f.read().split("\n")

    earliest_departure = int(earliest_departure)

    bus_ids = [int(bus_id) for bus_id in raw_bus_ids.split(",") if bus_id != "x"]
    remainders = [-1 * idx for idx, _ in enumerate(raw_bus_ids.split(",")) if _ != "x"]

    wait_time, bus = find_connection(earliest_departure, bus_ids)
    print(f"The next bus is {bus} with a wait time of {wait_time} minutes. Resulting in {bus * wait_time}.")

    timestamp = apply_chinese_remainder_theorem(numbers=bus_ids, remainders=remainders)
    print(f"The earliest time these constraints will be fulfilled is at timestamp {timestamp}.")

    years = (timestamp - earliest_departure) // (365 * 24 * 60)
    years_name = num2words(10 ** int(log(years, 10)))
    print(f"Or in approximately {years} years. That is well over {years_name.upper()} years.")


def find_connection(earliest_departure: int, bus_ids: list[int]) -> tuple[int, int]:
    wait_times = [(bus_id - (earliest_departure % bus_id), bus_id) for bus_id in bus_ids]
    wait_times.sort()

    return wait_times.pop(0)


def extended_gcd(a: int, b: int) -> tuple[int, int, int]:
    if a == 0:
        return b, 0, 1

    divisor, x1, y1 = extended_gcd(b % a, a)
    x = y1 - (b // a) * x1
    y = x1

    return divisor, x, y


def apply_chinese_remainder_theorem(numbers: list[int], remainders: list[int]) -> int:
    product = abs(prod(numbers))

    result = 0

    for number, remainder in zip(numbers, remainders):
        product_with_out_number = product // number

        _, inverse, _ = extended_gcd(product_with_out_number, number)

        result += remainder * product_with_out_number * inverse

    return result % product


if __name__ == "__main__":
    main("test.txt")
    main("input.txt")