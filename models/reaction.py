"""リアクションの表。

機能: S1 起動とデータベース接続
生成AI: 全部
人間の確認: 未
"""

from peewee import CharField, DateTimeField, ForeignKeyField

from services.current_time import now

from .db import BaseModel
from .slot import Slot


class Reaction(BaseModel):
    slot = ForeignKeyField(Slot, backref="reactions", on_delete="CASCADE")
    author_name = CharField(max_length=20)
    kind = CharField(max_length=20)
    created_at = DateTimeField(default=now)

    class Meta:
        indexes = ((("slot", "author_name", "kind"), True),)
