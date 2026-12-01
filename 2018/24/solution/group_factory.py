import re
from collections import defaultdict

from attack_types import AttackType
from group import Group
from team import Team


class GroupFactory:
    def __init__(self) -> None:
        self._units = defaultdict(int)

    def assemble_group(self, group_description: str, team: Team) -> Group:
        self._units[team] += 1

        re_match = re.match(
            pattern=r"^(\d+) units each with (\d+) hit points (\([a-z\s;,]+\) )?with an attack that does (\d+) ([a-z]+) damage at initiative (\d+)$",
            string=group_description,
        )

        if re_match is None:
            raise ValueError(f"Could not parse {group_description}")

        immunities = self.load_immunities(re_match.group(3))
        weaknesses = self.load_weaknesses(re_match.group(3))
        hit_points = int(re_match.group(2))
        size = int(re_match.group(1))
        damage = int(re_match.group(4))
        attack_type = AttackType(re_match.group(5))
        initiative = int(re_match.group(6))

        return Group(
            uid=self._units[team],
            hit_points=hit_points,
            damage=damage,
            size=size,
            weaknesses=weaknesses,
            immunities=immunities,
            team=team,
            initiative=initiative,
            attack_type=attack_type,
        )

    @staticmethod
    def load_weaknesses(weakness_description: str | None) -> set[AttackType]:
        weaknesses = set()

        if weakness_description is None or "weak" not in weakness_description:
            return weaknesses

        return GroupFactory.load_attack_types(description=weakness_description, name="weak")

    @staticmethod
    def load_immunities(immunity_description: str | None) -> set[AttackType]:
        immunities = set()

        if immunity_description is None or "immune" not in immunity_description:
            return immunities

        return GroupFactory.load_attack_types(description=immunity_description, name="immune")

    @staticmethod
    def load_attack_types(description: str, name: str) -> set[AttackType]:
        pattern = fr"{name} to ([a-z,\s]+)"

        re_match = re.search(pattern=pattern, string=description)

        if re_match is None:
            raise ValueError(f"Could not parse {description}")

        return {AttackType(_) for _ in re_match.group(1).split(", ")}
