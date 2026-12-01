class Passport:
    def __init__(self, passport_id: str, birth_year: int, issue_year: int, expiration_year: int, height_value: int,
                 height_unit: str, hair_color: str, eye_color: str, country_id: int | None) -> None:
        self.passport_id = passport_id
        self.birth_year = birth_year
        self.issue_year = issue_year
        self.expiration_year = expiration_year
        self.height_value = height_value
        self.height_unit = height_unit
        self.hair_color = hair_color
        self.eye_color = eye_color
        self.country_id = country_id
        self._is_valid = None

    @property
    def is_valid(self) -> bool | None:
        return self._is_valid

    @is_valid.setter
    def is_valid(self, value: bool) -> None:
        self._is_valid = value
