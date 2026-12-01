from delimiters import Closer
from system_line import SystemLine
from syntax_state import SyntaxState


def test_valid(line: str) -> None:
    system_line = SystemLine(line)

    assert system_line.syntax_state == SyntaxState.VALID
    assert system_line.syntax_error_score == 0
    assert system_line.invalid_character is None
    assert system_line.repair_sequence == ""
    assert system_line.repair_score == 0


def test_incomplete(line: str, sequence: str, score: int) -> None:
    system_line = SystemLine(line)

    assert system_line.syntax_state == SyntaxState.INCOMPLETE
    assert system_line.syntax_error_score == 0
    assert system_line.invalid_character is None
    assert system_line.repair_sequence == sequence
    assert system_line.repair_score == score


def test_corrupted(line: str,  score: int, character: Closer) -> None:
    system_line = SystemLine(line)

    assert system_line.syntax_state == SyntaxState.CORRUPTED
    assert system_line.syntax_error_score == score
    assert system_line.invalid_character is character
    assert system_line.repair_sequence == ""
    assert system_line.repair_score == 0


if __name__ == "__main__":
    valid_test_cases = [
        "[]",
        "([])",
        "{()()()}",
        "<([{}])>",
        "[<>({}){}[([])<>]]",
        "(((((((((())))))))))",
    ]

    for test_line in valid_test_cases:
        test_valid(line=test_line)


    incomplete_test_cases = [
        ("[({(<(())[]>[[{[]{<()<>>", "}}]])})]", 288957),
        ("[(()[<>])]({[<{<<[]>>(", ")}>]})", 5566),
        ("(((({<>}<{<{<>}{[]{[]{}", "}}>}>))))", 1480781),
        ("{<[[]]>}<{[{[{[]{()[[[]", "]]}}]}]}>", 995444),
        ("<{([{{}}[<[[[<>{}]]]>[]]", "])}>", 294),
    ]

    for test_line, expected_repair_sequence, expected_score in incomplete_test_cases:
        test_incomplete(line=test_line, sequence=expected_repair_sequence, score=expected_score)


    corrupted_test_cases = [
        ("{([(<{}[<>[]}>{[]{[(<()>", 1197, Closer.BRACE),
        ("[[<[([]))<([[{}[[()]]]", 3, Closer.PARENTHESIS),
        ("[{[{({}]{}}([{[{{{}}([]", 57, Closer.BRACKET),
        ("<{([([[(<>()){}]>(<<{{", 25137, Closer.CHEVRON),
        ("[<(<(<(<{}))><([]([]()", 3, Closer.PARENTHESIS),
    ]

    for test_line, expected_score, expected_character in corrupted_test_cases:
        test_corrupted(line=test_line, score=expected_score, character=expected_character)
