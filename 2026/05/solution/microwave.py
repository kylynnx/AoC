from button import Button


class Microwave:
    def __init__(self, buttons: list[Button], starting_value: int = 0) -> None:
        self._buttons = buttons
        self._starting_value = starting_value

    def _update_items(self, last_items: set[int]) -> set[int]:
        next_items = set()
        handled_items = set()

        for item in last_items:
            if item in handled_items:
                continue

            next_items.update({button.press(item) for button in self._buttons})
            handled_items.add(item)

        return next_items

    def get_limited_menu(self, presses: int) -> set[int]:
        all_items = set()
        last_press = {self._starting_value}

        for _ in range(presses):
            last_press = self._update_items(last_press)
            all_items.update(last_press)

        return all_items

    def get_full_menu(self) -> set[int]:
        all_items = set()

        last_press = {self._starting_value}

        while True:
            last_press = self._update_items(last_press)

            if last_press.issubset(all_items):
                return all_items

            all_items.update(last_press)
