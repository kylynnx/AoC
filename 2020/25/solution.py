def transformation_step(value: int, subject: int, modulus: int = 20201227) -> int:
    return (value * subject) % modulus


def find_loop_size(public_key: int) -> int:
    value = 1
    loop_size = 0

    while value != public_key:
        value = transformation_step(value, subject=7)
        loop_size += 1

    return loop_size


def transform(subject: int, loop_size: int) -> int:
    value = 1
    for _ in range(loop_size):
        value = transformation_step(subject=subject, value=value)

    return value


def main(input_file: str) -> None:
    with open(input_file, "r") as f:
        card_public_key, door_public_key = [int(_.strip()) for _ in f.readlines()]

    door_loop_size = find_loop_size(door_public_key)
    encryption_key = transform(subject=card_public_key, loop_size=door_loop_size)

    print(f"The shared encryption key is {encryption_key}.")


if __name__ == "__main__":
    main("test.txt")
    main("input.txt")
