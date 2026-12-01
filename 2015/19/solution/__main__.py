from analyzer import MoleculeAnalyzer
from molecule_factory import MoleculeFactory
from replacement_factory import ReplacementFactory
from reverse_replacement_deserialize import deserialize


def calibrate(replacement_strings: list[str], medicine: str) -> int:
    replacement_lookup = ReplacementFactory.generate(replacement_strings=replacement_strings)
    molecule_factory = MoleculeFactory(base_molecule=medicine, replacements=replacement_lookup)
    molecule_factory.produce_molecules()
    return molecule_factory.molecule_count


def analyze(replacement_strings: list[str], medicine: str) -> int:
    intermediates, finalizers = deserialize(replacement_strings=replacement_strings)
    molecule_analyzer = MoleculeAnalyzer(molecule=medicine, intermediates=intermediates, finalizers=finalizers)
    steps = molecule_analyzer.analyze()
    return steps


def main(filename: str) -> None:
    with open(filename) as f:
        replacements, medicine = f.read().split("\n\n")

    replacement_strings = [_.strip("\n") for _ in replacements.split("\n")]
    medicine = medicine.strip("\n")

    distinct_molecules = calibrate(replacement_strings, medicine)
    print(f"The factory can produce {distinct_molecules} molecules.")

    production_steps = analyze(replacement_strings, medicine)
    print(f"It takes {production_steps} steps to produce Rudolph's medicine.")


if __name__ == "__main__":
    main("../test.txt")
    main("../input.txt")
