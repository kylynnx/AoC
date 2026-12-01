from register import Register


def main(filename: str) -> None:
    register = Register()

    with open(filename) as _f:
        operations = [_.strip("\n") for _ in _f.readlines()]

    for op in operations:
        register.perform_operation(operation=op)

    print(f"The signal strength is {register.signal_strength}.")
    print(register.crt)


if __name__ == "__main__":
    main("../test.txt")
    main("../input.txt")
