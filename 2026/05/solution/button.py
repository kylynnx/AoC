class Button:
    def __init__(self, max_value: int = 9999) -> None:
        self._max_value = max_value

    def press(self, value: int) -> int:
        pass


class BackspaceButton(Button):
    def press(self, value: int) -> int:
        value_str = str(value)

        if len(value_str) == 1:
            return 0

        return int(value_str[:-1])


class OctalButton(Button):
    def press(self, value: int) -> int:
        result = int(oct(value)[2:])

        if result > self._max_value:
            return value

        return result


class SingleValueButton(Button):
    def __init__(self, value: int, max_value: int = 9999) -> None:
        super().__init__(max_value=max_value)
        self._value = value


class AppendButton(SingleValueButton):
    def __init__(self, value: int) -> None:
        super().__init__(value)
        self._str_value = str(value)

    def press(self, value: int) -> int:
        if value == 0:
            return self._value

        str_value = str(value)

        if len(str_value) == 4:
            return value

        return int(str_value + self._str_value)


class MultiplyButton(SingleValueButton):
    def press(self, value: int) -> int:
        result = value * self._value

        if result > self._max_value:
            return value

        return result


class DivideButton(SingleValueButton):
    def press(self, value: int) -> int:
        return value // self._value


class ReplaceButton(Button):
    def __init__(self, source: int, target: int, max_value: int = 9999) -> None:
        super().__init__(max_value=max_value)
        self._str_source = str(source)
        self._str_target = str(target)

    def press(self, value: int) -> int:
        result = int(str(value).replace(self._str_source, self._str_target))

        if result > self._max_value:
            return value

        return result
