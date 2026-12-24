"""日本時間の現在の日時。

機能: S1 起動とデータベース接続
生成AI: 全部
人間の確認: 未
"""

from datetime import datetime, timedelta, timezone

JST = timezone(timedelta(hours=9))


def now():
    # SQLite には時差の情報を入れないため、日本時間に直してから外す
    return datetime.now(JST).replace(tzinfo=None, microsecond=0)


def format_datetime(value):
    return value.isoformat(timespec="seconds")
