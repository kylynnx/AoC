from rule import Rule
from ticket import Ticket


class Scanner:
    def __init__(self, rules: list[Rule]) -> None:
        self._rules = rules
        self._names_to_positions = {}
        self._positions_to_names: dict = {}

    def _mismatched_values(self, ticket: Ticket) -> list[int]:
        return [value for value in ticket.values if all(value not in rule for rule in self._rules)]

    def get_error_value(self, ticket: Ticket) -> int:
        return sum(self._mismatched_values(ticket=ticket))

    def check(self, ticket: Ticket) -> bool:
        return len(self._mismatched_values(ticket=ticket)) == 0

    def determine_order(self, tickets: list[Ticket]) -> None:
        allowed_positions = []
        for rule in self._rules:
            possible_positions = set(range(len(self._rules)))
            possible_positions -= set(
                position for position in possible_positions
                if any(ticket.values[position] not in rule for ticket in tickets)
            )
            allowed_positions.append((possible_positions, rule.name))

        allowed_positions.sort()
        determined = set()

        for positions, rule_name in allowed_positions:
            positions -= determined

            if len(positions) != 1:
                raise ValueError("Seems unsolvable.")

            position = positions.pop()
            self._names_to_positions[rule_name] = position
            self._positions_to_names[position] = rule_name
            determined.add(position)

    def decode(self, ticket: Ticket) -> dict[str, int]:
        return {self._positions_to_names[idx]: value for idx, value in enumerate(ticket.values)}
