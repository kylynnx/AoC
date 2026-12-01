class Combatant:
    def __init__(self) -> None:
        self._hit_points = 0
        self._damage = 0
        self._armor = 0

    @property
    def hit_points(self) -> int:
        return self._hit_points

    @property
    def damage(self) -> int:
        return self._damage

    @property
    def armor(self) -> int:
        return self._armor
