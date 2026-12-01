from control_room_factory import ControlRoomFactory


def main(scan_file: str) -> None:
    control_room = ControlRoomFactory.construct(scan_file)
    control_room.analyze_scanner_data()
    print(f"The scan contains {len(control_room.beacons)} unique beacons.")
    print(f"The maximal distance between scanners is {control_room.max_scanner_distance}.")


if __name__ == "__main__":
    main("../test.txt")
    main("../input.txt")
