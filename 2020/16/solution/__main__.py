from math import prod

from rule import Rule
from scanner import Scanner
from ticket import Ticket


def main(filename: str, determine_order: bool = True) -> None:
    with open(filename) as f:
        rules, my_ticket, nearby_tickets = f.read().split("\n\n")

    rules = [Rule(_) for _ in rules.split("\n")]
    scanner = Scanner(rules=rules)
    nearby_tickets = [Ticket(_) for _ in nearby_tickets.split("\n")[1:]]

    my_ticket = Ticket(my_ticket.split("\n")[1])

    error_rate = sum(scanner.get_error_value(_) for _ in nearby_tickets)
    print(f"The ticket scanning error rate is {error_rate}.")

    if not determine_order:
        return

    valid_tickets = [_ for _ in nearby_tickets if scanner.check(_)]
    scanner.determine_order(valid_tickets)

    decoded = scanner.decode(my_ticket)
    departure_values = [v for k,v in decoded.items() if k.startswith("departure")]
    departure_product = prod(departure_values)

    print(f"Multiplying the departure values of my ticket produces {departure_product}.")


if __name__ == "__main__":
    main("../test_invalid.txt", determine_order=False)
    main("../test_sort.txt")
    main("../input.txt")
