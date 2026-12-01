from enum import Enum


class SyntaxState(Enum):
    VALID = "valid"
    INCOMPLETE = "incomplete"
    CORRUPTED = "corrupted"
