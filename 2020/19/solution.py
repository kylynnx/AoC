import re

SubRules = tuple[int, ...]
Options = list[SubRules]
References = dict[int, str | SubRules | Options]
Patterns = dict[int, str]


def main(filename: str, loops: bool = True, pattern_length: int = 8) -> None:
    with open(filename) as file:
        rules, messages = file.read().split("\n\n")

    messages = [_.strip() for _ in messages.split("\n")]

    patterns = load_patterns(rules)
    rule_zero = patterns[0]
    valid_messages = sum(re.fullmatch(rule_zero, message) is not None for message in messages)
    print(f"The list contains {valid_messages} valid messages.")

    if not loops:
        return

    rule_31 = patterns[31]
    rule_42 = patterns[42]
    loop_valid_messages = 0

    for message in messages:
        """
        Notice:
        0: 8 11
        8: 42 | 42 8
        11: 42 31 | 42 11 31
        
        combined: 
        0: 42 n-times 42 m-times 31 m-times
        
        minimal message: 42 42 31
        """
        if len(message) % pattern_length != 0 or len(message) < 3 * pattern_length:
            # message cannot e evenly divided into rules 42, 31
            # message is shorter than the minimal message
            continue

        if len(message) == 3 * pattern_length:
            # this can only be exactly the minimal message
            loop_valid_messages += re.fullmatch(rf"{rule_42}{rule_42}{rule_31}", message) is not None
        else:
            if re.fullmatch(rule_42, message[:pattern_length]) is None:
                # message must start with a 420-like pattern
                continue

            if re.fullmatch(rule_42, message[pattern_length:2 * pattern_length]) is None:
                # second part must also be a 42-like pattern
                continue

            if re.fullmatch(rule_31, message[-pattern_length:]) is None:
                # final part must be a 31-like pattern
                continue

            # so far we checked 42 42 (<unchecked>) 31, the unchecked part has this many parts:
            middle_parts = len(message) // pattern_length - 3

            # these middle parts must be generated from rule 42 for at least the first half (rounded up)
            valid_first_half = all(
                re.fullmatch(rule_42, message[(2 + _) * pattern_length:(3 + _) * pattern_length]) is not None
                for _ in range(middle_parts // 2 + middle_parts % 2)
            )

            if not valid_first_half:
                continue

            rule_to_check = 42
            # second half of the middle part can be any number of 42-likes and then only 31-likes
            for back_part in range(middle_parts // 2, 0, -1):
                message_part = message[pattern_length * -1 * (back_part + 1): pattern_length * -1 * back_part]
                if rule_to_check == 42 and re.fullmatch(rule_42, message_part) is None:
                    rule_to_check = 31

                if rule_to_check == 31 and re.fullmatch(rule_31, message_part) is None:
                    rule_to_check = -1
                    break

            loop_valid_messages += valid_first_half and rule_to_check > 0

    print(f"Allowing loops {loop_valid_messages} messages are valid.")


def load_patterns(rules: str) -> Patterns:
    references = build_references(rules=rules)
    return build_patterns(references=references)


def build_references(rules: str) -> References:
    raw_rules = {}
    for line in rules.split("\n"):
        rule_id, rule = line.split(": ")
        rule_id = int(rule_id)

        if re.match(r"\"[a-z]\"", rule):
            raw_rules[rule_id] = rf"{rule.strip("\"")}"

        else:
            if "|" in rule:
                referenced_rule_sets = []
                for option in rule.split(" | "):
                    referenced_rule_sets.append(load_subrules(option))

                raw_rules[rule_id] = referenced_rule_sets
            else:
                raw_rules[rule_id] = load_subrules(rule)

    return raw_rules


def build_patterns(references: References, root_id: int = 0) -> Patterns:
    patterns = {rule_id: rule for rule_id, rule in references.items() if isinstance(rule, str)}

    # This assumes every rule not used to construct rule 0 is irrelevant and not loaded
    build_pattern(rule_id=root_id, references=references, patterns=patterns)

    return patterns


def build_pattern(rule_id: int, references: References, patterns: Patterns) -> str:
    if rule_id in patterns:
        return patterns[rule_id]

    local_references = references[rule_id]
    if isinstance(local_references, list):
        sub_pattern = "|".join(
            combine_sub_rules(sub_rules=_, references=references, patterns=patterns) for _ in local_references
        )
        pattern = fr"({sub_pattern})"
    elif isinstance(local_references, tuple):
        pattern = combine_sub_rules(sub_rules=local_references, references=references, patterns=patterns)
    else:
        raise ValueError("Invalid local references type")

    patterns[rule_id] = pattern
    return pattern


def combine_sub_rules(sub_rules: SubRules, references: References, patterns: Patterns) -> str:
    sub_patterns = []
    for subr_rule_id in sub_rules:
        sub_pattern = build_pattern(rule_id=subr_rule_id, references=references, patterns=patterns)
        sub_patterns.append(sub_pattern)

    return "".join(sub_patterns)


def load_subrules(rule: str) -> SubRules:
    return tuple(int(_) for _ in rule.split(" "))


if __name__ == "__main__":
    main("test.txt", loops=False)
    main("test_loops.txt", loops=True, pattern_length=5)
    main("input.txt")
