def snafu_digit_to_decimal_digit(snafu_digit: str) -> int:
    if snafu_digit == "-":
        return -1

    if snafu_digit == "=":
        return -2

    return int(snafu_digit)


def snafu_to_decimal(snafu_number: str) -> int:
    result = 0
    factor = 1

    for char in snafu_number[::-1]:
        result += factor * snafu_digit_to_decimal_digit(char)
        factor *= 5

    return result


def decimal_to_snafu(number: int) -> str:
    factor = 5
    result = ""

    while number > 0:
        digit = number % factor
        number //= factor

        if digit <= 2:
            result += str(digit)
        elif digit == 3:
            result += "="
            number += 1
        elif digit == 4:
            result += "-"
            number += 1

    return result[::-1]


def main(input_file: str) -> None:
    with open(input_file) as f:
        snafu_numbers = [_.strip() for _ in f.readlines()]

    decimal_numbers = [snafu_to_decimal(_) for _ in snafu_numbers]
    total_fuel = sum(decimal_numbers)
    snafu_fuel = decimal_to_snafu(total_fuel)

    print(f"The SNAFU number to input is '{snafu_fuel}'.")


if __name__ == "__main__":
    main("test.txt")
    main("input.txt")
