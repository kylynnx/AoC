from monkey_map import MonkeyMap
from monkey_path import MonkeyPath
from path_finder import PathFinder


def main(input_file: str) -> None:
    with open(input_file) as f:
        map_string, path_string = f.read().split("\n\n")

    monkey_map = MonkeyMap(map_string)
    monkey_path = MonkeyPath(path_string)
    path_finder = PathFinder(monkey_map=monkey_map, monkey_path=monkey_path)
    path_finder.walk()

    print(f"The final password is {path_finder.password}")


if __name__ == "__main__":
    main("../test.txt")
    main("../input.txt")
