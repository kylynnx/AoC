from monkey_tree import MonkeyTree


def main(input_file: str) -> None:
    monkey_tree = MonkeyTree(input_file)
    result, contains_human = monkey_tree.get_value("root")
    print(f"The answer to the monkeys' riddle is {result}.")

    result = monkey_tree.make_equality_pass("root")
    print(f"To make root's test pass I yell out {result}.")


if __name__ == "__main__":
    main("../test.txt")
    main("../input.txt")
