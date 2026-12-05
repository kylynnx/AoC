from button_factory import ButtonFactory
from microwave import Microwave


class MicrowaveFactory:
    def __init__(self, button_factory: type[ButtonFactory] = ButtonFactory):
        self._button_factory = button_factory

    @classmethod
    def build(cls, filename: str, starting_value: int = 0) -> Microwave:
        with open(filename) as f:
            button_descriptions = f.read().strip().split(" ")

        buttons = [ButtonFactory.build(_) for _ in button_descriptions]

        return Microwave(buttons=buttons, starting_value=starting_value)
