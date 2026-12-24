"""部屋の表。

機能: S1 起動とデータベース接続
生成AI: 全部
人間の確認: 未
"""

from uuid import uuid4

from peewee import BooleanField, CharField, DateTimeField

from services.current_time import format_datetime, now
from services.options import CLOCKS, WALLPAPERS, default_avatar_image, option_image
from services.room_template import load_room_template

from .db import BaseModel

DEFAULT_CLOCK_STYLE = "classic"
DEFAULT_AVATAR_POSITION = "center"


def new_room_uid():
    return uuid4().hex


class Room(BaseModel):
    # 読み込んだ部屋は元の値を引き継ぐので、重複を許す（設計書 8.2）
    room_uid = CharField(max_length=32, default=new_room_uid)
    title = CharField(max_length=30)
    genre = CharField(max_length=20)
    wallpaper = CharField(max_length=20)
    clock_style = CharField(max_length=20, default=DEFAULT_CLOCK_STYLE)
    clock_label = CharField(max_length=10, default="")
    avatar_image = CharField(max_length=200, default=default_avatar_image)
    avatar_position = CharField(max_length=10, default=DEFAULT_AVATAR_POSITION)
    avatar_comment = CharField(max_length=30, default="")
    thumbnail_path = CharField(max_length=200, default="")
    is_initial = BooleanField(default=False)
    is_imported = BooleanField(default=False)
    created_at = DateTimeField(default=now)
    updated_at = DateTimeField(default=now)

    def filled_count(self):
        return sum(slot.is_filled() for slot in self.slots)

    def is_filled(self):
        return all(slot.is_filled() for slot in self.slots)

    def touch(self):
        self.updated_at = now()
        self.save()

    def update_settings(self, values):
        """確認済みの見た目を保存する。確認は services/settings_form.py で行う。"""
        for name, value in values.items():
            setattr(self, name, value)
        self.touch()

    def to_dict(self):
        template = load_room_template(self.genre)
        return {
            "id": self.id,
            "title": self.title,
            "genre": self.genre,
            "genre_name": template.name,
            "wallpaper": self.wallpaper,
            "wallpaper_image": option_image(WALLPAPERS, self.wallpaper),
            "clock_style": self.clock_style,
            "clock_image": option_image(CLOCKS, self.clock_style),
            "clock_label": self.clock_label,
            "avatar_image": self.avatar_image,
            "avatar_position": self.avatar_position,
            "avatar_comment": self.avatar_comment,
            "thumbnail": self.thumbnail_path or template.front_background(),
            "is_initial": self.is_initial,
            "is_imported": self.is_imported,
            "filled_count": self.filled_count(),
            "slot_count": self.slots.count(),
            "updated_at": format_datetime(self.updated_at),
        }
