from point import Point
from team import Team


class Unit:
    def __init__(self, position: Point, team: Team, hit_points: int = 200, attack_power: int = 3) -> None:
        self.position = position
        self.hit_points = hit_points
        self.attack_power = attack_power
        self.team = team
        self.is_alive = True

    def kill(self) -> None:
        self.is_alive = False
