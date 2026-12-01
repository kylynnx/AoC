class ValueRange:
    def __init__(self, minimum: int, maximum: int) -> None:
        self._minimum = minimum
        self._maximum = maximum

    def __contains__(self, item: int) -> bool:
        return self._minimum <= item <= self._maximum

    def __repr__(self) -> str:
        return f"{self._minimum} - {self._maximum}"


class CombinedValueRange:
    def __init__(self, left: ValueRange, right: ValueRange) -> None:
        self._left = left
        self._right = right

    def __contains__(self, item: int) -> bool:
        return item in self._left or item in self._right

    def __repr__(self) -> str:
        return f"{self._left} or {self._right}"


class Rule:
    def __init__(self, rule: str) -> None:
        name, ranges = rule.split(": ")
        self._name = name
        ranges = [
            ValueRange(*(int(_) for _ in value_range.split("-")))
            for value_range in ranges.split(" or ")
        ]
        self._combined_range = CombinedValueRange(*ranges)

    @property
    def name(self) -> str:
        return self._name

    def __contains__(self, item: int) -> bool:
        return item in self._combined_range

    def __repr__(self) -> str:
        return f"{self.name}: {self._combined_range}"
