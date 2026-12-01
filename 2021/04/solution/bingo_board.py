from collections.abc import Sized


class BingoBoard(Sized):
    def __init__(self, idx: int, board: str, numbers: list[int]) -> None:
        self._idx = idx
        self._is_won = False
        self._final_marked = None
        self._unmarked_sum = None
        self._marked_numbers = set()
        rows = [[int(_) for _ in line.strip().split(" ") if _] for line in board.splitlines()]
        self._rows = [set(_) for _ in rows]
        self._columns = [set(row[position] for row in rows) for position in range(len(rows))]
        self._play(numbers)

    def __len__(self) -> int:
        return len(self._marked_numbers)

    def __repr__(self) -> str:
        base = f"Board {self._idx}"
        if not self._is_won:
            return f"{base} looses."
        return f"{base} wins in {len(self)} turns with {self.final_score} points."

    @property
    def is_won(self) -> bool:
        return self._is_won

    @property
    def final_score(self) -> int:
        if not self._is_won:
            raise ValueError("Game is not won -> NO final score")

        if self._unmarked_sum is None:
            self._unmarked_sum = sum(
                sum(number for number in row if number not in self._marked_numbers) for row in self._rows
            )

        return self._final_marked * self._unmarked_sum

    def _play(self, numbers: list[int]) -> None:
        for number in numbers:
            self._marked_numbers.add(number)

            row_win = any(not (row - self._marked_numbers) for row in self._rows)
            is_won = row_win or any(not (column - self._marked_numbers) for column in self._columns)
            if is_won:
                self._is_won = True
                self._final_marked = number
                break
