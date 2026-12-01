class RiskLevelMap:
    def __init__(self, dim_x: int, dim_y: int, risk_levels: dict[complex, int]) -> None:
        self.dim_x = dim_x
        self.dim_y = dim_y
        self.risk_levels = risk_levels

    def __repr__(self) -> str:
        lines = []
        for y in range(self.dim_y):
            line = ""
            for x in range(self.dim_x):
                line += f"{self.risk_levels[x + 1j * y]}"
            lines.append(line)

        return "\n".join(lines)

    def extend(self, factor: int) -> RiskLevelMap:
        dim_x = factor * self.dim_x
        dim_y = factor * self.dim_y

        risk_levels = {k: v for k, v in self.risk_levels.items()}
        directions = [self.dim_x, 1j * self.dim_y, self.dim_x + 1j * self.dim_y]
        roots = {0}
        last_steps = {0}

        for distance in range(1, factor):
            additions = set()
            for step in last_steps:
                additions.update(step + direction for direction in directions)

            roots.update(additions)
            last_steps = additions

        for root in roots:
            risk_enhancement = int(abs(root.imag) + abs(root.real))

            for position, risk_level in self.risk_levels.items():
                new_risk_level = risk_level + risk_enhancement
                while new_risk_level > 9:
                    new_risk_level -= 9

                risk_levels[position + root] = new_risk_level

        return RiskLevelMap(dim_x=dim_x, dim_y=dim_y, risk_levels=risk_levels)
