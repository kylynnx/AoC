from passport_checker_factory import get_passport_checker
from passport_factory import PassportFactory


def get_height_value(height_string: str) -> int:
    try:
        return int(height_string)
    except ValueError:
        return int(height_string[:-2])


def main(filename: str) -> None:
    passport_factory = PassportFactory(
        required_fields=["byr", "iyr", "eyr", "hgt", "hcl", "ecl", "pid"],
        optional_fields=["cid"],
        attribute_map={
            "byr": {"birth_year"},
            "iyr": {"issue_year"},
            "eyr": {"expiration_year"},
            "hgt": {"height_value", "height_unit"},
            "hcl": {"hair_color"},
            "ecl": {"eye_color"},
            "pid": {"passport_id"},
            "cid": {"country_id"}
        },
        attribute_factory={
            "birth_year": int,
            "issue_year": int,
            "expiration_year": int,
            "height_value": get_height_value,
            "height_unit": lambda x: x[-2:],
            "country_id": int,
        },
    )
    passports = passport_factory.load_batch_file(filename)
    print(f"{len(passports)} passports have all required keys.")

    passport_checker = get_passport_checker()
    valid_passports = [_ for _ in passports if passport_checker.check(_)]
    print(f"Of these {len(valid_passports)} passports are valid.")


if __name__ == "__main__":
    main("../test.txt")
    main("../input.txt")
