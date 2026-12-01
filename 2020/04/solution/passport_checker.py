import re
from abc import ABC, abstractmethod

from passport import Passport


class PassportChecker:
    def __init__(self, rules: list[PassportRule]) -> None:
        self._rules = rules

    def check(self, passport: Passport) -> bool:
        is_valid = all(rule.is_fulfilled(passport) for rule in self._rules)
        passport.is_valid = is_valid
        return is_valid


class PassportRule(ABC):
    def __init__(self, attribute: str) -> None:
        self._attribute = attribute

    @abstractmethod
    def is_fulfilled(self, passport: Passport) -> bool:
        raise NotImplementedError()


class ValueRange[T]:
    def __init__(self, minimum: T, maximum: T) -> None:
        self._minimum = minimum
        self._maximum = maximum

    def __contains__(self, item: T) -> bool:
        return self._minimum <= item <= self._maximum


class ValueRangePassportRule[T](PassportRule):
    def __init__(self, attribute: str, minimum: T, maximum: T) -> None:
        super().__init__(attribute)
        self._range = ValueRange[T](minimum=minimum, maximum=maximum)

    def is_fulfilled(self, passport: Passport) -> bool:
        return getattr(passport, self._attribute) in self._range


class PatternPassportRule(PassportRule):
    def __init__(self, attribute: str, pattern: str) -> None:
        super().__init__(attribute)
        self._pattern = pattern

    def is_fulfilled(self, passport: Passport) -> bool:
        re_match = re.match(self._pattern, getattr(passport, self._attribute))

        return re_match is not None


class ModalPassportRule[T](PassportRule):
    def __init__(self, attribute: str, modes: dict[T, PassportRule]) -> None:
        super().__init__(attribute)
        self._modes = modes

    def is_fulfilled(self, passport: Passport) -> bool:
        mode = getattr(passport, self._attribute)

        if mode not in self._modes:
            return False

        return self._modes[mode].is_fulfilled(passport)


class ValueSetPassportRule[T](PassportRule):
    def __init__(self, attribute: str, allowed_values: set[T]) -> None:
        super().__init__(attribute)
        self._allowed_values = allowed_values

    def is_fulfilled(self, passport: Passport) -> bool:
        return getattr(passport, self._attribute) in self._allowed_values
