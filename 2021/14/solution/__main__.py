from pair_insertion_rules_factory import PairInsertionRulesFactory
from polymer import Polymer
from polymer_factory import PolymerFactory


def main(filename: str) -> None:
    with open(filename) as f:
        raw_polymer, raw_rules = f.read().split("\n\n")

    rules = PairInsertionRulesFactory.build(raw_rules)
    polymer_factory = PolymerFactory(rules)

    polymer = Polymer.from_formula(raw_polymer)
    new_polymer = polymer_factory.replace(polymer=polymer, steps=10)
    print(f"After 10 steps the quantity difference is {new_polymer.quantity_difference}.")

    huge_polymer = polymer_factory.replace(polymer=new_polymer, steps=30)
    print(f"After 40 steps the quantity difference is {huge_polymer.quantity_difference}.")


if __name__ == "__main__":
    main("../test.txt")
    main("../input.txt")
