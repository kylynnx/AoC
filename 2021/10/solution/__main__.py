from system_line import SystemLine
from syntax_state import SyntaxState


def main(filename: str) -> None:
    with open(filename) as f:
        system_lines = [SystemLine(_) for _ in f.readlines()]

    corrupted_lines = [line for line in system_lines if line.syntax_state is SyntaxState.CORRUPTED]
    syntax_error_score = sum(_.syntax_error_score for _ in corrupted_lines)
    print(f"The syntax error score of this system is {syntax_error_score}.")

    incomplete_lines = [line for line in system_lines if line.syntax_state is SyntaxState.INCOMPLETE]
    repair_scores = [_.repair_score for _ in incomplete_lines]
    repair_scores.sort()

    middle_score = repair_scores[len(repair_scores) // 2]
    print(f"After completing all lines, the middle score is {middle_score}.")


if __name__ == "__main__":
    main("../test.txt")
    main("../input.txt")
