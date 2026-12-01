from elf_hash import elf_hash_function


def main(filename: str) -> None:
    with open(filename, "r") as _f:
        initialization = _f.read().split(",")

    _result = 0
    for step in initialization:
        _result += elf_hash_function(initialization_step=step, modulus=256)

    print(f"The result of the initialisation sequence is {_result}.")


if __name__ == "__main__":
    main("../test.txt")
    main("../input.txt")
