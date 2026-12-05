from button import AppendButton, BackspaceButton, Button, DivideButton, MultiplyButton, OctalButton, ReplaceButton

class ButtonFactory:
    @classmethod
    def build(cls, description: str) -> Button:
        if "oct" in description:
            return OctalButton()

        if "bksp" in description:
            return BackspaceButton()

        description = description[1:-1]

        if "*" in description:
            return MultiplyButton(value=int(description[1:]))

        if "/" in description:
            return DivideButton(value=int(description[1:]))

        if "->" in description:
            source, target = description.split("->")
            return ReplaceButton(source=int(source), target=int(target))

        return AppendButton(value=int(description))
