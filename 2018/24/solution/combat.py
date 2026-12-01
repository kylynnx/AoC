from group import Group
from team import Team


class Stalemate(Exception):
    pass


def selection_initiative(group: Group) -> tuple[int, int]:
    return group.effective_power, group.initiative


class Combat:
    def __init__(self, combatants: list[Group]) -> None:
        self.groups = combatants
        self._combatants = {_.team for _ in combatants}

    @property
    def victor(self) -> Team:
        if len(self._combatants) != 1:
            raise ValueError("No winner found yet!")

        return self._combatants.pop()

    @property
    def finished(self) -> bool:
        return len({_.team for _ in self.groups}) < 2

    def copy(self, boost: int, boosted_team: Team) -> Combat:
        combatants = [_.copy(boost=boost if _.team == boosted_team else 0) for _ in self.groups]
        return Combat(combatants=combatants)

    def fight(self) -> None:
        self.groups.sort(key=selection_initiative, reverse=True)
        attacks = {}

        for attacker in self.groups:
            opponents = [_ for _ in self.groups if _.team != attacker.team and _ not in attacks.values()]
            defender  = attacker.choose_target(opponents)

            if defender is not None:
                attacks[attacker] = defender

        if not attacks:
            raise Stalemate()

        losses = 0

        self.groups.sort(key=lambda group: group.initiative, reverse=True)
        for attacker in self.groups:
            if attacker not in attacks or attacker.size <= 0:
                continue

            defender = attacks[attacker]
            starting_size = defender.size
            damage = attacker.determine_damage_to(defender)
            defender.take_damage(damage)
            losses += starting_size - defender.size

        if losses == 0:
            raise Stalemate()

        self.groups = [_ for _ in self.groups if _.effective_power > 0]
        self._combatants = {_.team for _ in self.groups}

    def get_team_size(self, team: Team) -> int:
        return sum(_.size for _ in self.groups if _.team == team)
