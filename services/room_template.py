"""部屋の定義ファイル（config/rooms/*.json）の読み込み。

機能: S2 見本書斎の自動作成
生成AI: 全部
人間の確認: 未
"""

import json
from http import HTTPStatus

from services.api_error import ApiError
from settings import CONFIG_DIR


class RoomTemplate:
    def __init__(self, data):
        self.genre = data["genre"]
        self.name = data["name"]
        self.description = data["description"]
        self.default_wallpaper = data["default_wallpaper"]
        self.walls = data["walls"]

    def slots(self):
        """全部の壁の枠。どの壁にあるかを wall に入れて返す。"""
        return [
            {**slot, "wall": wall_name}
            for wall_name, wall in self.walls.items()
            for slot in wall["slots"]
        ]

    def slot_keys(self):
        return [slot["slot_key"] for slot in self.slots()]

    def find_slot(self, slot_key):
        for slot in self.slots():
            if slot["slot_key"] == slot_key:
                return slot
        raise ValueError(f"{self.genre} の定義ファイルにない枠です: {slot_key}")

    def front_background(self):
        return self.walls["front"]["background"]


def _load_templates():
    files = sorted((CONFIG_DIR / "rooms").glob("*.json"))
    templates = [RoomTemplate(json.loads(file.read_text(encoding="utf-8"))) for file in files]
    return {template.genre: template for template in templates}


ROOM_TEMPLATES = _load_templates()


def load_room_template(genre):
    if genre not in ROOM_TEMPLATES:
        raise ApiError(HTTPStatus.BAD_REQUEST, "選べない部屋の種類です。", field="genre")
    return ROOM_TEMPLATES[genre]
