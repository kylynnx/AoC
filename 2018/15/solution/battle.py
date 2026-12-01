from collections import deque

from elf_death_exception import ElfDeathException
from point import Point
from team import Team
from unit import Unit


class Battle:
    def __init__(self, battle_map: str, elf_power: int = 3, raise_on_elf_death: bool = False) -> None:
        self._rounds = 0
        self._units: list[Unit] = []
        self._winner: Team | None = None
        self._battle_map_accessible_at = {}
        self._raise_on_elf_death = raise_on_elf_death

        with open(battle_map) as f:
            rows = [_.strip() for _ in f.readlines()]

        for y, row in enumerate(rows):
            for x, field in enumerate(row):
                self._battle_map_accessible_at[Point(x=x, y=y)] = (field != "#")

                if field in "EG":
                    team = Team(field)
                    if team is Team.ELF:
                        self._units.append(Unit(position=Point(x=x, y=y), team=team, attack_power=elf_power))
                    else:
                        self._units.append(Unit(position=Point(x=x, y=y), team=team))

    @property
    def rounds(self) -> int:
        return self._rounds

    @property
    def final_hit_points(self) -> int:
        winner = self.winner

        if winner is None:
            raise ValueError("No winner determined yet.")

        final_hp = sum(_.hit_points for _ in self._units if _.team == winner and _.is_alive)

        return final_hp

    @property
    def winner(self) -> Team | None:
        return self._winner

    @property
    def outcome(self) -> int:
        return self.rounds * self.final_hit_points

    def fight(self) -> None:
        while self._winner is None:
            round_completed = self._round()
            self._rounds += round_completed

    def _round(self) -> bool:
        battle_won = False

        for unit in sorted(self._units, key=lambda _: _.position):
            if not unit.is_alive:
                continue

            battle_won = self._turn(unit)
            if battle_won:
                self._winner = unit.team
                break

        return not battle_won

    def _turn(self, unit: Unit) -> bool:
        battle_won = self._move_unit(unit)

        if battle_won:
            return True

        enemies_in_range = sorted(
            [
                _ for _ in self._units
                if (
                    _.team == unit.team.enemy
                    and _.is_alive
                    and unit.position in _.position.neighbors
                )
            ],
            key=lambda _: (_.hit_points, _.position)
        )

        if enemies_in_range:
            targeted_opponent = enemies_in_range[0]
            targeted_opponent.hit_points -= unit.attack_power

            if targeted_opponent.hit_points <= 0:
                if self._raise_on_elf_death and targeted_opponent.team == Team.ELF:
                    raise ElfDeathException("An Elf dies. Rewind time and increase attack power!")

                targeted_opponent.kill()

        return False

    def _move_unit(self, unit: Unit) -> bool:
        alive_enemies = [_ for _ in self._units if _.is_alive and _.team == unit.team.enemy]

        if not alive_enemies:
            return True

        occupied = {_.position for _ in self._units if _.is_alive and _.position != unit.position}
        positions_in_range_of_enemy = {
            pt for enemy in alive_enemies for pt in enemy.position.neighbors
            if self._battle_map_accessible_at[pt] and pt not in occupied
        }

        if unit.position not in positions_in_range_of_enemy:
            target = self._find_move_for_unit(
                unit=unit,
                target_positions=positions_in_range_of_enemy,
                occupied=occupied,
            )

            if target:
                unit.position = target

        return False

    def _find_move_for_unit(self, unit: Unit, target_positions: set[Point], occupied: set[Point]) -> Point | None:
        destinations = deque([(unit.position, 0)])
        # This contains every position on the battle map. The value is the length of the shortest path to it from the
        # unit's current position and the previous step to get there.
        path_data: dict[Point, tuple[int, Point | None]] = {unit.position: (0, None)}
        visited = set()

        while destinations:
            position, distance = destinations.popleft()
            for neighbor in position.neighbors:
                if not self._battle_map_accessible_at[neighbor] or neighbor in occupied:
                    continue

                if neighbor not in path_data:
                    path_data[neighbor] = (distance + 1, position)
                else:
                    previous_distance, previous_position = path_data[neighbor]
                    if distance + 1 <= previous_distance and position < previous_position:
                        path_data[neighbor] = (distance + 1, position)

                if neighbor in visited:
                    continue

                if all(neighbor != destination[0] for destination in destinations):
                    destinations.append((neighbor, distance + 1))

            visited.add(position)

        end_positions = sorted(
            [
                (distance, position) for position, (distance, _) in path_data.items() if position in target_positions
            ]
        )

        if end_positions:
            _, closest = end_positions[0]
        else:
            return None

        if closest is None:
            raise ValueError()

        # Walking the path until we arrive at a position next to the unit's current one!
        while path_data[closest][0] > 1:
            closest = path_data[closest][1]

        return closest
