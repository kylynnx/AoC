class DirectoryWrapper:
    def __init__(self) -> None:
        self._size = 0
        self._subdirectories = {}

    def add_file(self, path: list[str], size: int) -> None:
        if len(path):
            sub_directory = path.pop(0)

            if sub_directory not in self._subdirectories:
                raise ValueError(f"Subdirectory {sub_directory} does not exist")

            self._subdirectories[sub_directory].add_file(path, size)
        else:
            self._size += size

    def add_directory(self, path: list[str], directory: str) -> None:
        if len(path):
            sub_directory = path.pop(0)

            if sub_directory not in self._subdirectories:
                raise ValueError(f"Subdirectory {sub_directory} does not exist")

            self._subdirectories[sub_directory].add_directory(path, directory)
        else:
            self._subdirectories[directory] = DirectoryWrapper()

    @property
    def size(self) -> int:
        subdirectories_size = sum(_.size for _ in self._subdirectories.values())
        return subdirectories_size + self._size

    @property
    def tree(self) -> list[DirectoryWrapper]:
        _tree = [self]

        for subdir in self._subdirectories.values():
            _tree += subdir.tree

        return _tree

    @property
    def dir_count(self) -> int:
        return 1 + sum([_.dir_count for _ in self._subdirectories.values()])
