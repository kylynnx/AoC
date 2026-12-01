from collections import defaultdict


def main() -> None:
    magic_a = [14, 15, 15, -6, 14, -4, 15, 15, 11, 0, 0, -3, -9, -9]
    magic_b = [1, 7, 13, 10, 0, 13, 11, 6, 1, 7, 11, 14, 4, 10]

    pairs = [(2, 3), (4, 5), (8, 9), (7, 10), (6, 11), (1, 12), (0, 13)]
    allowed_digits = defaultdict(list)

    for left, right in pairs:
        for left_digit in range(1, 10):
            if (right_digit := left_digit + magic_b[left] + magic_a[right]) in range(1, 10):
                allowed_digits[left].append((left_digit, right_digit))

    model_number_max_digits = [None] * 14
    model_number_min_digits = [None] * 14

    for left, right in pairs:
        left_digit, right_digit = allowed_digits[left][-1]
        model_number_max_digits[left] = left_digit
        model_number_max_digits[right] = right_digit

        left_digit, right_digit = allowed_digits[left][0]
        model_number_min_digits[left] = left_digit
        model_number_min_digits[right] = right_digit

    max_model_number = "".join(str(_) for _ in model_number_max_digits)
    min_model_number = "".join(str(_) for _ in model_number_min_digits)

    print(f"The maximal allowed model number is {max_model_number}.")
    print(f"The minimal allowed model number is {min_model_number}.")


if __name__ == "__main__":
    main()
