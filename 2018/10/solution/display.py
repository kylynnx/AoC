from particle import Particle


class Display:
    def __init__(self, particles: list[Particle]) -> None:
        self._particles = particles

    def __str__(self) -> str:
        min_x, max_x, min_y, max_y = self.bounding_coordinates()
        positions = [_.position.vector for _ in self._particles]

        display = ""

        for y in range(min_y, max_y + 1):
            for x in range(min_x, max_x + 1):
                if (x, y) in positions:
                    display += "#"
                else:
                    display += "."
            display += "\n"

        return display

    def __repr__(self) -> str:
        return str(self)

    def bounding_coordinates(self) -> tuple[int, int, int, int]:
        min_x = min(_.position.x for _ in self._particles)
        max_x = max(_.position.x for _ in self._particles)

        min_y = min(_.position.y for _ in self._particles)
        max_y = max(_.position.y for _ in self._particles)

        return min_x, max_x, min_y, max_y

    @property
    def size(self) -> int:
        min_x, max_x, min_y, max_y = self.bounding_coordinates()

        return abs(max_x - min_x) * abs(max_y - min_y)

    def step(self) -> None:
        for particle in self._particles:
            particle.move()
