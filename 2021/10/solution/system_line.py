from delimiters import decode_delimiter, Opener, Closer, invert, error_score, repair_score
from syntax_state import SyntaxState


class SystemLine:
    def __init__(self, line: str) -> None:
        self._delimiters = [decode_delimiter(_) for _ in line.strip()]
        state, character, repair = self._determine()
        self._syntax_error_score = error_score(character)
        self._syntax_state = state
        self._invalid_character: Closer | None = character
        self._repair: list[Closer] = repair
        self._repair_score: int = repair_score(repair)

    @property
    def invalid_character(self) -> Closer | None:
        return self._invalid_character

    @property
    def repair_sequence(self) -> str:
        return "".join(_.value for _ in self._repair)

    @property
    def repair_score(self) -> int:
        return self._repair_score

    @property
    def syntax_error_score(self) -> int:
        return self._syntax_error_score

    @property
    def syntax_state(self) -> SyntaxState:
        return self._syntax_state

    def _determine(self) -> tuple[SyntaxState, Closer | None, list[Closer]]:
        openers = []

        for delimiter in self._delimiters:
            if isinstance(delimiter, Opener):
                openers.append(delimiter)
            else:
                if openers:
                    opener = openers.pop()
                    expected_closer = invert(opener)

                    if delimiter is  expected_closer:
                        continue
                return SyntaxState.CORRUPTED, delimiter, []

        if openers:
            repair = []

            while openers:
                opener = openers.pop()
                repair.append(invert(opener))

            return SyntaxState.INCOMPLETE, None, repair

        return SyntaxState.VALID, None, []
