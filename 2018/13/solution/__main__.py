from track import Track


def main(filename: str) -> None:
    track = Track(filename)

    complex_position = track.move_until_first_collision()

    if complex_position is None:
        print("Unable to find collision point.")
        return

    collision_x = int(complex_position.real)
    collision_y = int(complex_position.imag)
    print(f"The first collision happens at {collision_x},{collision_y}.")

    last_position = track.move_until_one_cart_survives()
    if last_position:
        last_x = int(last_position.real)
        last_y = int(last_position.imag)
        print(f"The last functioning cart is at {last_x},{last_y}.")
    else:
        print(f"This track has an even number of carts. No sole survivor.")


if __name__ == "__main__":
    main("../test_first_collision.txt")
    main("../test_final_location.txt")
    main("../input.txt")
