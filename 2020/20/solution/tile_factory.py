import re

from tile import Tile


class TileFactory:
    def create(self, data: str) -> Tile:
        title, *content = data.split("\n")

        content = [_.replace(".", "o") for _ in content]
        uid = self.get_uid(title=title)
        return Tile(uid=uid, content=content)

    @staticmethod
    def get_uid(title: str) -> int:
        re_match = re.match(r"Tile (\d+):", title)

        if re_match is None:
            raise ValueError(f"Invalid tile title '{title}'")

        return int(re_match.group(1))
