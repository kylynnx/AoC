def main(filename: str, determine_my_seat: bool = True) -> None:
    with open(filename) as f:
        boarding_passes = [BoardingPass(encoded=_.strip()) for _ in f.readlines()]

    maximal_boarding_pass = max(boarding_passes, key=lambda bp: bp.seat_id)
    print(f"The maximal seat ID is: {maximal_boarding_pass.seat_id} for {maximal_boarding_pass}.")

    if not determine_my_seat:
        return

    seat_ids = {_.seat_id for _ in boarding_passes}
    my_seat_id = set(range(min(seat_ids), max(seat_ids) + 1)).difference(seat_ids).pop()
    my_boarding_pass = BoardingPass(seat_id=my_seat_id)
    print(
        f"My seat is {my_boarding_pass} with seat ID {my_seat_id}, its binary space partitioning is "
        f"{my_boarding_pass.encoded}."
    )


class BoardingPass:
    def __init__(self, encoded: str | None = None, seat_id: int | None = None) -> None:
        if seat_id is None and encoded is None:
            raise ValueError("Must provide seat_id or encoded value")

        if encoded is not None:
            self._encoded = encoded
            self._row = BoardingPass._decode_value(lower="F", upper="B", encoded_value=encoded[:-3])
            self._column = BoardingPass._decode_value(lower="L", upper="R", encoded_value=encoded[-3:])
        else:
            self._row = seat_id // 8
            self._column = seat_id % 8
            self._encoded = (
                BoardingPass._encode_value(lower="F", upper="B", value=self._row, length=7)
                +
                BoardingPass._encode_value(lower="L", upper="R", value=self._column, length=3)
            )

    def __repr__(self) -> str:
        return f"Seat {self._row}{self.column}"

    @property
    def column(self) -> str:
        return chr(self._column + ord("A"))

    @property
    def encoded(self) -> str:
        return self._encoded

    @property
    def row(self) -> int:
        return self._row

    @property
    def seat_id(self) -> int:
        return self._row * 8 + self._column

    @staticmethod
    def _decode_value(encoded_value: str, lower: str, upper: str) -> int:
        return int(encoded_value.replace(lower, "0").replace(upper, "1"), 2)

    @staticmethod
    def _encode_value(lower: str, upper: str, value: int, length: int) -> str:
        encoded_value = bin(value)[2:]
        encoded_value = encoded_value.zfill(length)

        return encoded_value.replace("0", lower).replace("1", upper)


if __name__ == "__main__":
    main("test.txt", determine_my_seat=False)
    main("input.txt")
