"""アプリを使うテストの土台。一時フォルダのデータベースを使い、自分の部屋を壊さない。

機能: S1 起動とデータベース接続
生成AI: 全部
人間の確認: 未
"""

import tempfile
import unittest
from pathlib import Path

from app import create_app
from models import Room, db


class AppTestCase(unittest.TestCase):
    def setUp(self):
        temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(temp_dir.cleanup)
        self.addCleanup(db.close)
        self.database_path = Path(temp_dir.name) / "test.db"
        self.app = create_app(self.database_path)
        self.client = self.app.test_client()

    def initial_room(self):
        return Room.get(Room.is_initial)
