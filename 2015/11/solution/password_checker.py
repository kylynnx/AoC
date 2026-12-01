from rules import Rule


class PasswordChecker:
    def __init__(self, rules: list[type[Rule]]) -> None:
        self._rules = rules

    def check(self, password: str) -> bool:
        return all(rule.check(password) for rule in self._rules)
