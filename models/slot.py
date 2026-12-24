"""枠の表。

機能: S1 起動とデータベース接続
生成AI: 全部
人間の確認: 未
"""

from peewee import CharField, DateField, DateTimeField, ForeignKeyField, TextField

from services.current_time import now
from services.reaction_kinds import REACTION_KIND_NAMES
from services.room_template import load_room_template

from .db import BaseModel
from .room import Room

STATUS_SAMPLE = "sample"
STATUS_EMPTY = "empty"
STATUS_PLANNED = "planned"
STATUS_DONE = "done"
FILLED_STATUSES = (STATUS_PLANNED, STATUS_DONE)
EXPERIENCED_STATUSES = (STATUS_DONE, STATUS_SAMPLE)

TAG_SEPARATOR = ","


class Slot(BaseModel):
    room = ForeignKeyField(Room, backref="slots", on_delete="CASCADE")
    slot_key = CharField(max_length=30)
    status = CharField(max_length=10, default=STATUS_EMPTY)
    title = CharField(max_length=40, default="")
    image_path = CharField(max_length=200, default="")
    happened_on = DateField(null=True)
    memo = TextField(default="")
    knowledge_note = TextField(default="")
    tags = CharField(max_length=120, default="")
    updated_at = DateTimeField(default=now)

    class Meta:
        indexes = ((("room", "slot_key"), True),)

    def is_filled(self):
        return self.status in FILLED_STATUSES

    def has_knowledge(self):
        return self.knowledge_note != ""

    def has_experience(self):
        return self.memo != "" and self.status in EXPERIENCED_STATUSES

    def can_receive_feedback(self):
        return self.is_filled()

    def tag_list(self):
        return self.tags.split(TAG_SEPARATOR) if self.tags else []

    def reaction_counts(self):
        """4種類すべての数。0件の種類も入れる。"""
        kinds = [reaction.kind for reaction in self.reactions]
        return {kind: kinds.count(kind) for kind in REACTION_KIND_NAMES}

    def to_dict(self):
        place = load_room_template(self.room.genre).find_slot(self.slot_key)
        return {
            "id": self.id,
            "room_id": self.room_id,
            "slot_key": self.slot_key,
            "label": place["label"],
            "wall": place["wall"],
            "status": self.status,
            "title": self.title,
            "image_path": self.image_path,
            "happened_on": self.happened_on.isoformat() if self.happened_on else None,
            "memo": self.memo,
            "knowledge_note": self.knowledge_note,
            "tags": self.tag_list(),
            "has_knowledge": self.has_knowledge(),
            "has_experience": self.has_experience(),
            "comment_count": self.comments.count(),
            "reaction_counts": self.reaction_counts(),
        }
