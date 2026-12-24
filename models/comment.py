"""コメントの表。

機能: S1 起動とデータベース接続
生成AI: 全部
人間の確認: 未
"""

from uuid import uuid4

from peewee import CharField, DateTimeField, ForeignKeyField

from services.current_time import format_datetime, now

from .db import BaseModel
from .slot import Slot


def new_comment_uid():
    return uuid4().hex


class Comment(BaseModel):
    slot = ForeignKeyField(Slot, backref="comments", on_delete="CASCADE")
    comment_uid = CharField(max_length=32, default=new_comment_uid)
    author_name = CharField(max_length=20)
    body = CharField(max_length=200)
    slot_title = CharField(max_length=40)
    created_at = DateTimeField(default=now)

    class Meta:
        # comment_uid だけで重複を禁止すると、見学用と元の部屋が同じPCにあるとき取り込めない
        indexes = ((("slot", "comment_uid"), True),)

    def to_dict(self):
        return {
            "id": self.id,
            "author_name": self.author_name,
            "body": self.body,
            "slot_title": self.slot_title,
            "is_for_previous_title": self.slot_title != self.slot.title,
            "created_at": format_datetime(self.created_at),
        }
