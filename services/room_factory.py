"""部屋と、その全部の枠を作る。

機能: S2 見本書斎の自動作成（A3 でも使う）
生成AI: 全部
人間の確認: 未
"""

from models import Room, Slot, db
from services.room_template import load_room_template


def create_room(title, genre, is_initial=False):
    template = load_room_template(genre)
    # 途中で失敗したときに、枠の足りない部屋が残らないようにする
    with db.atomic():
        room = Room.create(
            title=title,
            genre=genre,
            wallpaper=template.default_wallpaper,
            is_initial=is_initial,
        )
        for slot_key in template.slot_keys():
            Slot.create(room=room, slot_key=slot_key)
    return room


def can_create_room():
    """最初の書斎の枠が全部埋まっていれば増築できる（設計書 8.8）。"""
    return Room.get(Room.is_initial).is_filled()
