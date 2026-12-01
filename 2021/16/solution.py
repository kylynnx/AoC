from math import prod


def decode(message: str) -> str:
    return bin(int(message, 16))[2:].zfill(4 * len(message))


def load(message: str) -> tuple[int | None, int | None, str]:
    if len(message) <= 6:
        return None, None, message

    version, package_type, payload = message[:3], message[3:6], message[6:]
    version = int(version, 2)
    package_type = int(package_type, 2)
    value = 0

    if package_type == 4:
        value, payload = load_value(payload)

    else:
        length_type_id, payload = payload[0], payload[1:]

        if length_type_id == "0":
            sub_version_sum, sub_values, payload = load_sub_packages_type_zero(payload=payload)
        else:
            sub_version_sum, sub_values, payload = load_sub_packages_type_one(payload=payload)

        version += sub_version_sum

        value += apply_operator(values=sub_values, package_type=package_type)

    return version, value, payload


def load_value(payload: str) -> tuple[int, str]:
    start = 0
    reading = True
    value = ""

    while reading:
        raw_value = payload[start: start + 5]

        reading = raw_value[0] == "1"
        value += raw_value[1:]
        start += 5

    return int(value, 2), payload[start:]


def load_sub_packages_type_zero(payload: str) -> tuple[int, list[int], str]:
    sub_packet_length = int(payload[:15], 2)
    subpackets_bits = payload[15:15 + sub_packet_length]
    payload = payload[15 + sub_packet_length:]
    version = 0
    values = []

    sub_version, sub_value, subpacket_message = load(subpackets_bits)
    while sub_version is not None:
        version += sub_version
        values.append(sub_value)
        sub_version, sub_value, subpacket_message = load(subpacket_message)

    return version, values, payload


def load_sub_packages_type_one(payload: str) -> tuple[int, list[int], str]:
    number_of_subpackets = int(payload[:11], 2)
    payload = payload[11:]
    version = 0
    values = []

    for _ in range(number_of_subpackets):
        sub_version, sub_value, payload = load(payload)
        version += sub_version
        values.append(sub_value)

    return version, values, payload


def apply_operator(values: list[int], package_type: int) -> int:
    match package_type:
        case 0:
            return sum(values)
        case 1:
            return prod(values)
        case 2:
            return min(values)
        case 3:
            return max(values)
        case 5:
            return 1 if values[0] > values[1] else 0
        case 6:
            return 1 if values[0] < values[1] else 0
        case 7:
            return 1 if values[0] == values[1] else 0
        case _:
            raise ValueError(f"Unknown package type {package_type}")


def main(filename: str) -> None:
    with open(filename) as f:
        hex_message = f.read().strip()

    message = decode(hex_message)
    version_sum, value, _ = load(message=message)
    print(f"The sum of all versions in this message is {version_sum}.")
    print(f"The encoded value is {value}.")


if __name__ == "__main__":
    version_test_cases = [
        ("D2FE28", 6),
        ("8A004A801A8002F478", 16),
        ("620080001611562C8802118E34", 12),
        ("C0015000016115A2E0802F182340", 23),
        ("A0016C880162017C3686B18A3D4780", 31),
    ]

    for test_bits, expected_version in version_test_cases:
        binary_string = decode(test_bits)
        result_version, _, _ = load(binary_string)
        assert result_version == expected_version


    value_test_cases = [
        ("D2FE28", 2021),
        ("C200B40A82", 3),
        ("04005AC33890", 54),
        ("880086C3E88112", 7),
        ("CE00C43D881120", 9),
        ("D8005AC2A8F0", 1),
        ("F600BC2D8F", 0),
        ("9C005AC2F8F0", 0),
        ("9C0141080250320F1802104A08", 1),
    ]


    main("input.txt")
