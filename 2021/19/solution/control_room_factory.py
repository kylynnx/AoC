from control_room import ControlRoom
from scanner_analyzer import ScannerAnalyzer
from scanner_factory import ScannerFactory


class ControlRoomFactory:
    @classmethod
    def construct(cls, scan_file: str, required_matches: int = 12) -> ControlRoom:
        scanners = ScannerFactory.load(scan_file=scan_file)
        scanner_analyzer = ScannerAnalyzer(required_matches=required_matches)
        return ControlRoom(scanners=scanners, scanner_analyzer=scanner_analyzer)
