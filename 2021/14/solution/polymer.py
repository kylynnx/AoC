from collections import defaultdict


class Polymer:
    def __init__(self, pairs: dict[str, int]) -> None:
        self._pairs = pairs

    @classmethod
    def from_formula(cls, formula: str) -> Polymer:
        start = 0
        pairs = {}
        while start < len(formula) - 1:
            pair = formula[start: start + 2]
            pairs[pair] = 1
            start += 1

        return Polymer(pairs)

    @property
    def pairs(self) -> dict[str, int]:
        return self._pairs

    @property
    def quantity_difference(self) -> int:
        elements = defaultdict(int)

        for pair, quantity in self._pairs.items():
            for element in pair:
                elements[element] += quantity

        max_quantity = max(elements.values())
        min_quantity = min(elements.values())
        difference = max_quantity - min_quantity

        return difference // 2 + difference % 2
