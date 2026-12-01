class Cart:
    def __init__(self, position: complex, direction: complex) -> None:
        self.position = position
        self.direction = direction
        self._intersections = 0
        self._is_alive = True
        self._id = position

    @property
    def is_alive(self) -> bool:
        return self._is_alive

    @property
    def id(self) -> complex:
        return self._id

    def move(self) -> None:
        self.position += self.direction

    def handle_track(self, track_point: str) -> None:
        match track_point:
            case "+":
                self.direction *= -1j * 1j ** self._intersections
                self._intersections = (self._intersections + 1) % 3
            case "/":
                if self.direction.real == 0:
                    self.direction *= 1j
                else:
                    self.direction *= -1j
            case "\\":
                if self.direction.real == 0:
                    self.direction *= -1j
                else:
                    self.direction *= 1j
            case _:
                pass

    def kill(self) -> None:
        self._is_alive = False
