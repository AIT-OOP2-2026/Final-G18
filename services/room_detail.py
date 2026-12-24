"""部屋ページで使うデータをまとめる。

機能: S3 部屋データの取得
生成AI: 全部
人間の確認: 未
"""

from models import MapPin, Slot
from services.reaction_kinds import REACTION_KINDS
from services.room_factory import can_create_room
from services.room_template import load_room_template


def build_room_detail(room):
    """設計書 10.3 の形にまとめる。"""
    return {
        "room": room.to_dict(),
        "walls": load_room_template(room.genre).walls,
        "slots": [slot.to_dict() for slot in room.slots.order_by(Slot.id)],
        "map_pins": [pin.to_dict() for pin in room.map_pins.order_by(MapPin.id)],
        "reaction_kinds": REACTION_KINDS,
        "can_create_room": can_create_room(),
    }
