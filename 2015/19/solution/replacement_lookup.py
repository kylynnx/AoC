from collections import defaultdict
from typing import Iterator


class ReplacementLookup:
    def __init__(self) -> None:
        self._replacements = defaultdict(set)

    def add_replacement(self, target: str, replacement: str) -> None:
        self._replacements[target].add(replacement)

    def get_replacements(self, target: str) -> set[str]:
        return self._replacements[target]

    def __iter__(self) -> Iterator[tuple[str, str]]:
        for target, replacements in self._replacements.items():
            for replacement in replacements:
                yield target, replacement
