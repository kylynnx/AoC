class Ticket:
    def __init__(self, ticket: str) -> None:
        self.values = [int(_) for _ in ticket.split(",")]
