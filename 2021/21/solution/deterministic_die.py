class DeterministicDie:
    def __init__(self, sides: int, rolls: int = 3) -> None:
        self._sides = sides
        self._rolls = rolls
        self._pos = 0
        self._roll_count = 0

    @property
    def roll_count(self) -> int:
        return self._roll_count

    def __next__(self) -> int:
        items = [(self._pos + _) % self._sides + 1 for _ in range(self._rolls)]

        self._pos = self._pos + self._rolls
        if self._pos >= self._sides:
            self._pos -= self._sides

        self._roll_count += self._rolls

        return sum(items)
