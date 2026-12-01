class Game:
    def __init__(self, one: list[int], two: list[int]) -> None:
        self._one = one
        self._two = two
        self._player_one_wins = None

    @property
    def player_one_wins(self) -> bool:
        if self._player_one_wins is None:
            self._play()

        return self._player_one_wins

    @property
    def winning_deck(self) -> list[int]:
        if self._player_one_wins is None:
            self._play()

        if self._player_one_wins:
            return self._one

        return self._two

    def _play(self) -> None:
        while self._player_one_wins is None:
            self._round()

    def _round(self) -> None:
        one_card = self._one.pop(0)
        two_card = self._two.pop(0)

        one_wins = one_card > two_card

        self._add_cards(one_wins_round=one_wins, one_card=one_card, two_card=two_card)

    def _add_cards(self, one_wins_round: bool, one_card: int, two_card: int) -> None:
        if one_wins_round:
            self._one.append(one_card)
            self._one.append(two_card)
        else:
            self._two.append(two_card)
            self._two.append(one_card)

        if not (self._one and self._two):
            self._player_one_wins = bool(self._one)
