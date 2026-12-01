from eye_color import EyeColor
from passport_checker import (
    ModalPassportRule, PatternPassportRule, ValueRangePassportRule, ValueSetPassportRule, PassportChecker
)
from unit import Unit


def get_passport_checker() -> PassportChecker:
    birth_year_rule = ValueRangePassportRule[int](attribute="birth_year", minimum=1920, maximum=2002)
    issue_year_rule = ValueRangePassportRule[int](attribute="issue_year", minimum=2010, maximum=2020)
    expiration_year_rule = ValueRangePassportRule[int](attribute="expiration_year", minimum=2020, maximum=2030)
    height_rule = ModalPassportRule[str](
        attribute="height_unit",
        modes={
            Unit.CENTIMETER.value: ValueRangePassportRule[int](attribute="height_value", minimum=150, maximum=193),
            Unit.INCH.value: ValueRangePassportRule[int](attribute="height_value", minimum=59, maximum=76),
        }
    )
    hair_color_rule = PatternPassportRule(attribute="hair_color", pattern="^#[0-9a-f]{6}$")
    eye_color_rule = ValueSetPassportRule[str](attribute="eye_color", allowed_values={_.value for _ in EyeColor})
    passport_id_rule = PatternPassportRule(attribute="passport_id", pattern="^[0-9]{9}$")

    return PassportChecker(
        rules=[
            birth_year_rule,
            issue_year_rule,
            expiration_year_rule,
            height_rule,
            hair_color_rule,
            eye_color_rule,
            passport_id_rule,
        ]
    )
