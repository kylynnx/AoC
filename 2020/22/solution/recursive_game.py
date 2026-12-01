from game import Game


class RecursiveGame(Game):
    def __init__(self, one: list[int], two: list[int]) -> None:
        super().__init__(one=one, two=two)
        self._seen_states = list()

    def _round(self) -> None:
        if self._one in self._seen_states:
            self._player_one_wins = True
            return

        self._seen_states.append(self._one[:])
        one_card = self._one.pop(0)
        two_card = self._two.pop(0)

        if one_card <= len(self._one) and two_card <= len(self._two):
            one_wins = type(self)(one=self._one[:one_card], two=self._two[:two_card]).player_one_wins
        else:
            one_wins = one_card > two_card

        self._add_cards(one_wins_round=one_wins, one_card=one_card, two_card=two_card)
