import re


def main(clear_password: str, initial_scrambled_password: str, operations_file: str) -> None:
    with open(operations_file) as f:
        operations = [_.strip("\n") for _ in f.readlines()]

    scrambled_password=scramble_password(unscrambled_password=clear_password, operations=operations)
    print(f"The scrambled passcode is {scrambled_password}.")

    unscrambled_password = unscramble_password(scrambled_password=initial_scrambled_password, operations=operations)
    print(f"The unscrambled passcodes are {unscrambled_password}.")


def scramble_password(unscrambled_password: str, operations: list[str]) -> str:
    scrambled_password = unscrambled_password
    for operation in operations:
        scrambled_password = execute_operation(target=scrambled_password, operation=operation)
    return scrambled_password


def unscramble_password(scrambled_password: str, operations: list[str]) -> str:
    reverse_map = build_reverse_map(len(scrambled_password))

    unscrambled_password = scrambled_password
    for operation in operations[::-1]:
        unscrambled_password = execute_operation(
            target=unscrambled_password, operation=operation, reverse=True, reverse_map=reverse_map
        )

    return unscrambled_password


def build_reverse_map(length: int) -> dict[int, int]:
    reverse_map = {}
    for position in range(length):
        passcode = "b" * position + "a" + "b" * (length - position - 1)
        forward_password = rotate_based_on_letter(
            passcode, operation="rotate based on position of letter a", reverse=False, reverse_map=None
        )

        forward_position = forward_password.index("a")
        required_rotation_to_reverse = forward_position - position

        if required_rotation_to_reverse < 0:
            required_rotation_to_reverse += length

        reverse_map[forward_position] = required_rotation_to_reverse

    return reverse_map


def execute_operation(target: str, operation: str, reverse: bool = False, reverse_map: dict[int, int] | None = None) -> str:
    if operation.startswith("swap position"):
        return swap_positions(target=target, operation=operation)

    elif operation.startswith("swap letter"):
        return swap_letters(target=target, operation=operation)

    elif operation.startswith("reverse"):
        return reverse_positions(target=target, operation=operation)

    elif operation.startswith("move"):
        return move_positions(target=target, operation=operation, reverse=reverse)

    elif operation.startswith("rotate based"):
        return rotate_based_on_letter(target=target, operation=operation, reverse=reverse, reverse_map=reverse_map)

    return rotate_by_offset(target=target, operation=operation, reverse=reverse)


def swap_positions(target: str, operation: str) -> str:
    match = re.match(r"swap position (\d+) with position (\d+)", operation)

    if match is None:
        raise ValueError(f"Invalid operation: {operation}")

    x = int(match.group(1))
    y = int(match.group(2))

    if x == y:
        return target
    elif x > y:
        return _swap(target=target, front=y, back=x)

    return _swap(target=target, front=x, back=y)


def _swap(target: str, front: int, back: int) -> str:
    return target[:front] + target[back] + target[front+1:back] + target[front] + target[back+1:]


def swap_letters(target: str, operation: str) -> str:
    re_match = re.match(r"swap letter ([a-z]) with letter ([a-z])", operation)

    if re_match is None:
        raise ValueError(f"Invalid operation: {operation}")

    first_letter = re_match.group(1)
    idx_first_letter = target.index(first_letter)

    second_letter = re_match.group(2)
    idx_second_letter = target.index(second_letter)

    if idx_first_letter == idx_second_letter:
        return target

    target = _set_letter(target=target, idx=idx_first_letter, letter=second_letter)
    target = _set_letter(target=target, idx=idx_second_letter, letter=first_letter)

    return target


def _set_letter(target: str, idx: int, letter: str) -> str:
    return target[:idx] + letter + target[idx+1:]


def reverse_positions(target: str, operation: str) -> str:
    re_match = re.match(r"reverse positions (\d+) through (\d+)", operation)

    if re_match is None:
        raise ValueError(f"Invalid operation: {operation}")

    x = int(re_match.group(1))
    y = int(re_match.group(2))

    if x == y:
        return target

    return target[:x] + target[x:y + 1][::-1] + target[y + 1:]


def move_positions(target: str, operation: str, reverse: bool) -> str:
    re_match = re.match(r"move position (\d+) to position (\d+)", operation)

    if re_match is None:
        raise ValueError(f"Invalid operation: {operation}")

    from_position = int(re_match.group(1))
    to_position = int(re_match.group(2))

    if reverse:
        from_position, to_position = to_position, from_position

    from_letter = target[from_position]

    if from_position == to_position:
        return target

    if from_position > to_position:
        return target[:to_position] + from_letter + target[to_position:from_position] + target[from_position + 1:]

    return target[:from_position] + target[from_position + 1:to_position + 1] + from_letter + target[to_position + 1:]


def rotate_based_on_letter(target: str, operation: str, reverse: bool, reverse_map: dict[int, int] | None) -> str:
    if reverse and reverse_map is None:
        raise ValueError("Must provide `reverse_map` for reverse operations.")

    if reverse_map is None:
        reverse_map = {}

    re_match = re.match(r"rotate based on position of letter ([a-z])", operation)

    if re_match is None:
        raise ValueError(f"Invalid operation: {operation}")

    steps = target.index(re_match.group(1))

    if reverse:
        steps = reverse_map[steps]
    else:
        if steps >= 4:
            steps += 1
        steps += 1
        steps = len(target) - steps

        if steps < 0:
            steps += len(target)

    if steps == 0:
        return target

    return _rotate(target=target, steps=steps)


def rotate_by_offset(target: str, operation: str, reverse: bool) -> str:
    re_match = re.match(r"rotate (left|right) (\d+) steps?", operation)

    if re_match is None:
        raise ValueError(f"Invalid operation: {operation}")

    steps = int(re_match.group(2))

    if steps == 0:
        return target

    rotate_left = re_match.group(1) == "left"

    if reverse:
        steps = len(target) - steps

    if rotate_left:
        return _rotate(target=target, steps=steps)

    return _rotate(target=target, steps=len(target) - steps)


def _rotate(target: str, steps: int) -> str:
    return target[steps:] + target[:steps]


if __name__ == "__main__":
    main(clear_password="abcde", initial_scrambled_password="decab", operations_file="test.txt")
    main(clear_password="abcdefgh", initial_scrambled_password="fbgdceah", operations_file="input.txt")
