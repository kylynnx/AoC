class BeamSplitter:
    def __init__(self) -> None:
        self._is_active = False

    @property
    def is_active(self) -> bool:
        return self._is_active

    def activate(self) -> None:
        self._is_active = True
