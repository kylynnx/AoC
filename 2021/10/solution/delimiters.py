from enum import Enum
from typing import overload


class Opener(Enum):
    PARENTHESIS = "("
    BRACKET = "["
    BRACE = "{"
    CHEVRON = "<"


class Closer(Enum):
    PARENTHESIS = ")"
    BRACKET = "]"
    BRACE = "}"
    CHEVRON = ">"


def decode_delimiter(delimiter: str) -> Closer | Opener:
    if delimiter in Closer:
        return Closer(delimiter)

    return Opener(delimiter)


def error_score(closer: Closer | None) -> int:
    match closer:
        case Closer.PARENTHESIS:
            return 3
        case Closer.BRACKET:
            return 57
        case Closer.BRACE:
            return 1197
        case Closer.CHEVRON:
            return 25137
        case _:
            return 0


@overload
def invert(delimiter: Opener) -> Closer: ...


@overload
def invert(delimiter: Closer) -> Opener: ...


def invert(delimiter: Opener | Closer) -> Opener | Closer:
    if isinstance(delimiter, Closer):
        return Opener[delimiter.name]

    return Closer[delimiter.name]


def _repair_value(closer: Closer) -> int:
    match closer:
        case Closer.PARENTHESIS:
            return 1
        case Closer.BRACKET:
            return 2
        case Closer.BRACE:
            return 3
        case _:  # Closer.CHEVRON:
            return 4


def repair_score(repair: list[Closer]) -> int:
    score = 0
    for closer in repair:
        score *= 5
        score += _repair_value(closer)

    return score
