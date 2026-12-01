import re


class Gear:
    def __init__(self, gear_string: str):
        gear_match = re.match(r"{x=([0-9]+),m=([0-9]+),a=([0-9]+),s=([0-9]+)}", gear_string)

        if gear_match is None:
            raise ValueError(f"Invalid gear string: {gear_string}")

        self._x = int(gear_match.group(1))
        self._m = int(gear_match.group(2))
        self._a = int(gear_match.group(3))
        self._s = int(gear_match.group(4))

    @property
    def x(self) -> int:
        return self._x

    @property
    def m(self) -> int:
        return self._m

    @property
    def a(self) -> int:
        return self._a

    @property
    def s(self) -> int:
        return self._s

    @property
    def xmas(self) -> int:
        return self._x + self._m + self._a + self._s
