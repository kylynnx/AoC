from cavern import Cavern


def main(filename: str) -> None:
    cavern = Cavern(filename)

    cavern.simulate(steps=100)
    print(f"After 100 steps {cavern.flashes} flashes have happened.")

    steps = 100
    while cavern.energy_level > 0:
        steps += 1
        cavern.simulate(steps=1)

    print(f"All octopi are synchronized at step {steps}.")


if __name__ == "__main__":
    main("../test.txt")
    main("../input.txt")
