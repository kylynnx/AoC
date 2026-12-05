from microwave_factory import MicrowaveFactory


def main(filename: str) -> None:
    microwave = MicrowaveFactory().build(filename)

    menu = microwave.get_limited_menu(presses=3)
    print(f"After 3 presses the sum of the menu is {sum(menu)}.")

    menu = microwave.get_full_menu()
    print(f"Allowing for any number of presses the sum is {sum(menu)}.")


if __name__ == "__main__":
    main("../test.txt")
    main("../input.txt")
