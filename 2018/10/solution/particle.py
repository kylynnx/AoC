from point import Point


class Particle:
    def __init__(self, position: Point, velocity: Point) -> None:
        self._position = position
        self._velocity = velocity

    def __str__(self) -> str:
        return f"position: {str(self._position)}, velocity: {str(self._velocity)}"

    def __repr__(self) -> str:
        return str(self)

    @property
    def position(self) -> Point:
        return self._position

    def move(self) -> None:
        self._position += self._velocity

    def copy(self) -> Particle:
        return Particle(self._position.copy(), self._velocity.copy())
