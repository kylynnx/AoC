def main(filename: str) -> None:
    with open(filename) as f:
        groups = [_ for _ in f.read().split("\n\n")]

    anyone_yes_sum = sum(count_questions_anyone_answered(_) for _ in groups)
    print(f"The sum of questions anyone in a group answered is {anyone_yes_sum}.")

    everyone_yes_sum = sum(count_questions_everyone_answered(_) for _ in groups)
    print(f"When everyone needs to answer the sum becomes: {everyone_yes_sum}.")


def count_questions_anyone_answered(group: str) -> int:
    anyone_yes_questions = set()

    for member in group.split("\n"):
        anyone_yes_questions |= set(_ for _ in member)

    return len(anyone_yes_questions)


def count_questions_everyone_answered(group: str) -> int:
    members = group.split("\n")

    everyone_yes_questions = {_ for _ in members[0]}

    for member in members[1:]:
        everyone_yes_questions.intersection_update({_ for _ in member})

    return len(everyone_yes_questions)


if __name__ == "__main__":
    main("test.txt")
    main("input.txt")
