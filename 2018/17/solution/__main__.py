from ground import Ground

def main(filename: str) -> None:
    with open(filename) as f:
        scans = [_.strip() for _ in f.readlines()]

    ground = Ground(scans=scans)
    ground.simulate_flow()
    with open("out.txt", "w") as f:
        f.write(repr(ground))

    print(f"In total {ground.reachable_positions} tiles can be reached by the water.")


if __name__ == "__main__":
    main("../input.txt")
