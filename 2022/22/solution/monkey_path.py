from typing import Iterator


class MonkeyPath:
    def __init__(self, path_string: str) -> None:
        self._path = []

        steps = ""
        for char in path_string:
            if char in ("R", "L"):
                turn = 1j if char == "R" else -1j
                self._path.append((int(steps), turn))
                steps = ""
            else:
                steps += char

    def __iter__(self) -> Iterator[tuple[int, complex]]:
        return iter(self._path)
