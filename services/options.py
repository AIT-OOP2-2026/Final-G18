"""選べる壁紙・時計・アバターの一覧。

機能: S2 見本書斎の自動作成（B5、B6 でも使う）
生成AI: 全部
人間の確認: 未
"""

import json

from settings import CONFIG_DIR


def _load(file_name):
    return json.loads((CONFIG_DIR / file_name).read_text(encoding="utf-8"))


WALLPAPERS = _load("wallpapers.json")
CLOCKS = _load("clocks.json")
AVATARS = _load("avatars.json")


def option_image(options, option_id):
    """一覧から id が同じものを探し、画像の場所を返す。"""
    for option in options:
        if option["id"] == option_id:
            return option["image"]
    raise ValueError(f"定義ファイルにない id です: {option_id}")


def default_avatar_image():
    return AVATARS[0]["image"]
