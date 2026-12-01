import re

from linear_algebra import Coordinate
from scanner import Scanner


class ScannerFactory:
    @classmethod
    def load(cls, scan_file: str) -> list[Scanner]:
        with open(scan_file, "r") as file:
            scan_content = file.read()

        scanner_strings = scan_content.split("\n\n")

        return [cls._load_scanner(scanner_string=_) for _ in scanner_strings]

    @classmethod
    def _load_scanner(cls, scanner_string: str) -> Scanner:
        title, *beacons_string = scanner_string.split("\n")

        uid = cls._load_uid(title)
        beacons = cls._load_beacons(beacons_string)
        return Scanner(uid=uid, beacons=beacons)

    @classmethod
    def _load_beacons(cls, beacons_strings: list[str]) -> list[Coordinate]:
        beacons = [cls._load_beacon(_) for _ in beacons_strings]
        return beacons

    @staticmethod
    def _load_beacon(beacon_string: str) -> Coordinate:
        coordinates = [int(_) for _ in beacon_string.split(",")]

        return Coordinate(*coordinates)

    @staticmethod
    def _load_uid(title: str) -> int:
        uid_match = re.search(r"(\d+)", title)

        if not uid_match:
            raise ValueError(f"Invalid title {title}")

        return int(uid_match.group())
