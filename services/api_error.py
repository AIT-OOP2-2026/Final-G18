"""利用者に伝えるエラー。

機能: S5 通信、エラー表示、編集禁止の判定
生成AI: 全部
人間の確認: 未
"""

class ApiError(Exception):
    """app.py が {"error": 文章, "field": 入力欄} の形に直して返す（設計書 10.1）。"""

    def __init__(self, status, message, field=None):
        super().__init__(message)
        self.status = status
        self.message = message
        self.field = field

    def to_dict(self):
        body = {"error": self.message}
        if self.field is not None:
            body["field"] = self.field
        return body
