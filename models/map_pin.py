"""地図のピンの表。

機能: S1 起動とデータベース接続
生成AI: 全部
人間の確認: 未
"""

from peewee import CharField, DateTimeField, FloatField, ForeignKeyField

from services.current_time import now

from .db import BaseModel
from .room import Room
from .slot import Slot


class MapPin(BaseModel):
    room = ForeignKeyField(Room, backref="map_pins", on_delete="CASCADE")
    slot = ForeignKeyField(Slot, backref="map_pins", null=True, on_delete="SET NULL")
    place_name = CharField(max_length=20)
    x_percent = FloatField()
    y_percent = FloatField()
    created_at = DateTimeField(default=now)

    class Meta:
        table_name = "map_pin"

    def to_dict(self):
        return {
            "id": self.id,
            "slot_id": self.slot_id,
            "place_name": self.place_name,
            "x_percent": self.x_percent,
            "y_percent": self.y_percent,
        }
