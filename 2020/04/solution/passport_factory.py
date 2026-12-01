from typing import Callable, Any

from passport import Passport


class PassportFactory:
    def __init__(self, required_fields: list[str], optional_fields: list[str], attribute_map: dict[str, set[str]],
                 attribute_factory: dict[str, Callable[[str], Any]], defaults: dict[str, Any] | None = None) -> None:
        self._required_fields = required_fields
        self._optional_fields = optional_fields
        self._attribute_map = attribute_map
        self._attribute_factory = attribute_factory
        self._defaults = defaults or {}

    def load_batch_file(self, filename: str) -> list[Passport]:
        with open(filename) as f:
            content = [_ for _ in f.read().split("\n\n")]

        passports = []
        for description in content:
            passport = self.load_passport(description)
            if passport is not None:
                passports.append(passport)

        return passports

    def load_passport(self, passport_description: str) -> Passport | None:
        if not all(_ in passport_description for _ in self._required_fields):
            return None

        passport_values: dict[str, int | str | None] = {
            attribute: None for _ in self._optional_fields for attribute in self._attribute_map[_]
        }
        passport_values.update(self._defaults)

        for item in passport_description.replace("\n", " ").split(" "):
            key, value = item.split(":")

            for attribute in self._attribute_map[key]:
                attribute_value = (
                    self._attribute_factory[attribute](value) if attribute in self._attribute_factory else value
                )
                passport_values[attribute] = attribute_value

        return Passport(**passport_values)
