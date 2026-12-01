from cavern_factory import CavernFactory
from path_finder import PathFinder


def main(filename: str) -> None:
    cavern_system = CavernFactory.build(filename=filename)
    path_finder = PathFinder(cavern_system=cavern_system)
    paths = path_finder.find_all_valid_paths(start="start", end="end")
    print(f"This cave system has {paths} valid paths.")

    paths = path_finder.find_all_valid_paths(start="start", end="end", allow_one_small_twice=True)
    print(f"Allowing to visit one small cave twice raises that to {paths} paths.")


if __name__ == "__main__":
    main("../tests/test_small.txt")
    main("../tests/test_larger.txt")
    main("../tests/test_even_larger.txt")
    main("../input.txt")
