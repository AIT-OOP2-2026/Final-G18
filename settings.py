"""アプリ全体の設定値。

機能: S1 起動とデータベース接続
生成AI: 全部
人間の確認: 未
"""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
CONFIG_DIR = BASE_DIR / "config"
DATABASE_PATH = BASE_DIR / "instance" / "my_memory_room.db"

# 個人の写真を扱うため、自分のPCからだけ開けるようにする（設計書 15.1）
HOST = "127.0.0.1"
PORT = 8080

# 部屋ファイルには複数の写真が入るため、30MBまで受け取る
MAX_CONTENT_LENGTH = 30 * 1024 * 1024
