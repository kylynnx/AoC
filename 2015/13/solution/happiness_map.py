from collections import defaultdict


class HappinessMap:
    def __init__(self) -> None:
        self._happiness_changes: dict[str, dict[str, int]] = defaultdict(dict)
        self._people: set[str] = set()

    @property
    def people(self) -> set[str]:
        return self._people

    def add_happiness_change(self, left: str, right: str, change: int) -> None:
        self._people.add(left)
        self._people.add(right)
        self._happiness_changes[left][right] = change

    def get_happiness_change(self, left: str, right: str) -> int:
        return self._happiness_changes[left][right]
