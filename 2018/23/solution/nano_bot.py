from position import Position


class NanoBot:
    def __init__(self, uid: int, center: Position, signal_radius: int) -> None:
        self.uid = uid
        self.center = center
        self.signal_radius = signal_radius
