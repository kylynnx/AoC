from gas_jet import GasJet
from rock import RockIterator
from simulation import simulate


def main(input_file: str) -> None:
    with open(input_file) as f:
        gas_jet_pattern = f.read()

    gas_jet = GasJet(gas_jet_pattern)
    rocks = RockIterator()
    simulated_rocks = 2022
    max_height = simulate(rocks, gas_jet, simulated_rocks)
    print(f"After {simulated_rocks} have settled the chamber is filled to a height of {max_height} units.")

    rocks.reset()
    gas_jet.reset()
    simulated_rocks = 1000000000000
    max_height = simulate(rocks, gas_jet, simulated_rocks)
    print(f"After {simulated_rocks} the height is {max_height} units.")


if __name__ == "__main__":
    main("../input.txt")
