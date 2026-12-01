from rules import Rule


class WordChecker:
    def __init__(self, rules: list[type[Rule]]) -> None:
        self._rules = rules

    def check(self, words: list[str]) -> int:
        return sum(self._check_word(word) for word in words)

    def _check_word(self, word: str) -> bool:
        return all(_.check(word) for _ in self._rules)
