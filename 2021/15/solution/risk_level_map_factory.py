from risk_level_map import RiskLevelMap


class RiskLevelMapFactory:
    @staticmethod
    def build(filename: str) -> RiskLevelMap:
        with open(filename) as f:
            lines = [_.strip() for _ in f.readlines()]

        dim_y = len(lines)
        dim_x = len(lines[0])

        risk_levels = {}
        for y, line in enumerate(lines):
            for x, raw_value in enumerate(line):
                risk_levels[x + 1j * y] = int(raw_value)

        return RiskLevelMap(dim_x=dim_x, dim_y=dim_y, risk_levels=risk_levels)
