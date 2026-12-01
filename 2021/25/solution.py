def main(input_file: str) -> None:
    with open(input_file) as f:
        data = [_.strip() for _ in f.readlines()]

    steps = 0
    moving = True

    while moving:
        steps += 1
        moving = False

        new_data = []
        for row in data:
            if row[0] == "." and row[-1] == ">":
                row = "<" + row[1:-1] + ":"

            new_row = row.replace(">.", ".>").replace("<", ">").replace(":", ".")
            new_data.append(new_row)
            moving = moving or new_row != row

        data = ["".join(i) for i in zip(*new_data)]
        new_data = []
        for column in data:
            if column[0] == "." and column[-1] == "v":
                column = "^" + column[1:-1] + ":"

            new_column = column.replace("v.", ".v").replace("^", "v").replace(":", ".")
            new_data.append(new_column)
            moving = moving or new_column != column

        data = ["".join(i) for i in zip(*new_data)]

    print(f"The sea cucumbers stop moving on step {steps}.")


if __name__ == "__main__":
    main("test.txt")
    main("input.txt")
