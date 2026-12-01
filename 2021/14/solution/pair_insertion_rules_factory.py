class PairInsertionRulesFactory:
    @staticmethod
    def build(raw_rules: str) -> dict[str, set[str]]:
        rules = {}

        for rule in raw_rules.split("\n"):
            source, target = rule.split(" -> ")
            left, right = source
            rules[source] = {f"{left}{target}", f"{target}{right}"}

        return rules
