from collections import defaultdict

from polymer import Polymer


class PolymerFactory:
    def __init__(self, rules: dict[str, set[str]]) -> None:
        self._rules = rules

    def replace(self, polymer: Polymer, steps: int = 1) -> Polymer:
        for _ in range(steps):
            polymer = self._replace_step(polymer)
        return polymer

    def _replace_step(self, polymer: Polymer) -> Polymer:
        new_pairs = defaultdict(int)

        for pair, quantity in polymer.pairs.items():
            if pair in self._rules:
                for result_pair in self._rules[pair]:
                    new_pairs[result_pair] += quantity
            else:
                new_pairs[pair] = quantity

        return Polymer(new_pairs)
