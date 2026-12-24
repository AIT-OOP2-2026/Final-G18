"""データベース接続と、全部の表の土台。

機能: S1 起動とデータベース接続
生成AI: 全部
人間の確認: 未
"""

from peewee import Model, SqliteDatabase

# 場所は起動時に決める。テストで自分の部屋のデータを壊さないため
db = SqliteDatabase(None)


class BaseModel(Model):
    class Meta:
        database = db
