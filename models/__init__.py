"""モデルの一覧と、表の作成。

機能: S1 起動とデータベース接続
生成AI: 全部
人間の確認: 未
"""

from .comment import Comment
from .db import db
from .map_pin import MapPin
from .reaction import Reaction
from .room import Room
from .slot import Slot

MODELS = [Room, Slot, Comment, Reaction, MapPin]


def initialize_database(database_path):
    """データベースの場所を決めて、足りない表を作る。"""
    database_path.parent.mkdir(parents=True, exist_ok=True)
    # 指定しないと、部屋を消しても枠やコメントが残る（設計書 8.1）
    db.init(str(database_path), pragmas={"foreign_keys": 1})
    with db.connection_context():
        db.create_tables(MODELS, safe=True)
