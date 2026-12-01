from assignment_set import AssignmentSet


def main(filename: str) -> None:
    with open(filename, "r") as _f:
        assignment_lines = [_.strip("\n") for _ in _f.readlines()]

    assignment_sets = [AssignmentSet(_) for _ in assignment_lines]

    redundant_assignments = sum(_.redundant for _ in assignment_sets)
    print(f"In {redundant_assignments} assignments one range fullt contains the other.")

    overlapping_assignments = sum(_.overlaps() for _ in assignment_sets)
    print(f"Overlapping ranges occur in {overlapping_assignments} assignments.")


if __name__ == "__main__":
    main("../test.txt")
    main("../input.txt")
