def main() -> None:
    minimum = search_minimum_fast()
    print(f"The largest non-negative integer to cause the program to halt with fewest instructions is {minimum}.")

    maximum = search_maximum_fast()
    print(f"The largest possible value is {maximum}.")


def search_minimum_fast() -> int:
    r5 = 65536
    r4 = 1855046

    while True:
        r4 = (((r4 + (r5 & 255)) & 16777215) * 65899) & 16777215

        if 256 > r5:
            return r4
        else:
            r5 //= 256


def search_maximum_fast() -> int:
    r4 = 0
    seen_values = set()
    largest_unique_value = -1

    while True:
        r5 = r4 | 65536
        r4 = 1855046

        while True:
            r4 = (((r4 + (r5 & 255)) & 16777215) * 65899) & 16777215

            if 256 > r5:
                if r4 not in seen_values:
                    seen_values.add(r4)
                    largest_unique_value = r4
                    break
                else:
                    return largest_unique_value
            else:
                r5 //= 256


if __name__ == "__main__":
    main()
