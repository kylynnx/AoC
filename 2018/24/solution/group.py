from attack_types import AttackType
from team import Team


def target_sorting(option: tuple[Group, int]) -> tuple[int, int, int]:
    group, damage = option

    return damage, group.effective_power, group.initiative


class Group:
    def __init__(self, uid: int, hit_points: int, damage: int, size: int, weaknesses: set[AttackType],
                 immunities: set[AttackType], initiative: int, team: Team, attack_type: AttackType) -> None:
        self.uid = uid
        self.attack_type = attack_type
        self.damage = damage
        self.hit_points = hit_points
        self.immunities = immunities
        self.initiative = initiative
        self.size = size
        self.team = team
        self.weaknesses = weaknesses

    def __repr__(self) -> str:
        return f"{self.team.value} {self.uid} ({self.hit_points} HP, {self.size} units, {self.damage} DMG, INI {self.initiative})"

    def copy(self, boost: int) -> Group:
        return Group(
            uid=self.uid,
            hit_points=self.hit_points,
            damage=self.damage + boost,
            size=self.size,
            weaknesses=self.weaknesses,
            immunities=self.immunities,
            initiative=self.initiative,
            team=self.team,
            attack_type=self.attack_type
        )

    def take_damage(self, damage: int) -> None:
        if damage == 0:
            return

        killed_units = damage // self.hit_points

        self.size -= killed_units

    @property
    def effective_power(self) -> int:
        return self.damage * self.size

    def choose_target(self, opponents: list[Group]) -> Group | None:
        candidates = [(opponent, self.determine_damage_to(opponent)) for opponent in opponents]
        candidates = [(o, d) for o, d in candidates if d > 0]

        if not candidates:
            return None

        target = max(candidates, key=target_sorting)

        if not target:
            return None

        return target[0]

    def determine_damage_to(self, opponent: Group) -> int:
        if self.attack_type in opponent.immunities:
            return 0

        if self.attack_type in opponent.weaknesses:
            return 2 * self.effective_power

        return self.effective_power
