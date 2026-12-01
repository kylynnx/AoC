from typing import Callable


def main(filename: str) -> None:
    with open(filename) as f:
        lines = [_.strip() for _ in f.readlines()]

    policies = [range_based_policy, position_based_policy]
    range_valid_passwords, position_valid_passwords = count_valid_passwords(lines, policies=policies)
    print(f"Using the range based policy, {range_valid_passwords} passwords are valid.")
    print(f"Checking based on positions, {position_valid_passwords} passwords are valid.")


def count_valid_passwords(lines: list[str], policies: list[Callable[[str, str, int, int], bool]]) -> list[int]:
    valid_passwords = [0] * len(policies)

    for line in lines:
        parameters, password = line.split(": ")
        values, letter = parameters.split(" ")
        start, end = [int(_) for _ in values.split("-")]

        for idx, policy in enumerate(policies):
            if policy(password, letter, start, end):
                valid_passwords[idx] += 1

    return valid_passwords


def range_based_policy(password: str, letter: str, min_occurrence: int, max_occurrence: int) -> bool:
    return min_occurrence <= password.count(letter) <= max_occurrence


def position_based_policy(password: str, letter: str, front_position: int, back_position: int) -> bool:
    return (password[front_position - 1] == letter) ^ (password[back_position - 1] == letter)


if __name__ == "__main__":
    main("test.txt")
    main("input.txt")
