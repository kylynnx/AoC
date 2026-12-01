from collections import defaultdict

from cart import Cart


class Track:
    def __init__(self, filename: str) -> None:
        self._carts = []
        self._tracks = defaultdict(str)

        with open(filename) as f:
            rows = [_.strip("\n") for _ in f.readlines()]

        for y, line in enumerate(rows):
            for x, position in enumerate(line):
                match position:
                    case ">":
                        self._carts.append(
                            Cart(position=x + (y * 1j), direction=1)
                        )
                    case "<":
                        self._carts.append(
                            Cart(position=x + (y * 1j), direction=-1)
                        )
                    case "v":
                        self._carts.append(
                            Cart(position=x + (y * 1j), direction=1j)
                        )
                    case "^":
                        self._carts.append(
                            Cart(position=x + (y * 1j), direction=-1j)
                        )
                    case "+" | "/" | "\\":
                        self._tracks[x + (y * 1j)] = position
                    case _:
                        continue

    def move(self) -> complex | None:
        collision_position = None

        for cart in self._carts:
            if not cart.is_alive:
                continue

            cart.move()
            cart.handle_track(self._tracks[cart.position])

            colocated_carts = [_ for _ in self._carts if _.id != cart.id and _.position == cart.position and _.is_alive]
            if colocated_carts:
                cart.kill()
                collision_position = cart.position

                for colocated_cart in colocated_carts:
                    colocated_cart.kill()

        self._carts = [_ for _ in self._carts if _.is_alive]
        self._carts.sort(key=lambda _: (_.position.imag, _.position.real))

        return collision_position

    def move_until_first_collision(self) -> complex | None:
        collision_position = None

        while collision_position is None:
            collision_position = self.move()

        return collision_position

    def move_until_one_cart_survives(self) -> complex | None:
        final_position = None

        while len(self._carts) > 1:
            self.move()

        if self._carts:
            final_position = self._carts[0].position

        return final_position
