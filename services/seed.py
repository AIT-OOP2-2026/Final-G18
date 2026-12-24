"""最初の書斎と見本を作る。

機能: S2 見本書斎の自動作成
生成AI: 全部
人間の確認: 未
"""

import json

from models import Room, Slot, db
from models.slot import STATUS_SAMPLE, TAG_SEPARATOR
from services.room_factory import create_room
from settings import CONFIG_DIR

INITIAL_ROOM_TITLE = "知の書斎"
INITIAL_ROOM_GENRE = "study"
INITIAL_CLOCK_LABEL = "夕方"
INITIAL_AVATAR_COMMENT = "枠を押してみてね"


def seed_initial_room():
    """最初の書斎がないときだけ作る。何回起動しても増えない。"""
    if Room.select().where(Room.is_initial).exists():
        return

    samples = json.loads((CONFIG_DIR / "samples.json").read_text(encoding="utf-8"))
    with db.atomic():
        room = create_room(INITIAL_ROOM_TITLE, INITIAL_ROOM_GENRE, is_initial=True)
        room.clock_label = INITIAL_CLOCK_LABEL
        room.avatar_comment = INITIAL_AVATAR_COMMENT
        room.save()
        for sample in samples:
            slot = Slot.get(Slot.room == room, Slot.slot_key == sample["slot_key"])
            slot.status = STATUS_SAMPLE
            slot.title = sample["title"]
            slot.image_path = sample["image"]
            slot.memo = sample["memo"]
            slot.knowledge_note = sample["knowledge_note"]
            slot.tags = TAG_SEPARATOR.join(sample["tags"])
            slot.save()
