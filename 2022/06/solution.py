def find_marker(comm_string: str, marker_length: int) -> int:
    current_start = 0

    while current_start < len(comm_string) - marker_length:
        received_letters = comm_string[current_start:current_start + marker_length]
        if len(received_letters) == len(set(received_letters)):
            return current_start + marker_length

        current_start += 1

    return -1


def main(filename: str) -> None:
    with open(filename) as _f:
        communication = _f.read().strip()

    start_of_packet_marker_position = find_marker(communication, marker_length=4)
    print(f"The first start-of-packet marker is at position {start_of_packet_marker_position}.")

    start_of_message_marker_position = find_marker(communication, marker_length=14)
    print(f"The first start-of-message marker is at position {start_of_message_marker_position}.")


if __name__ == "__main__":
    main("test.txt")
    main("input.txt")
