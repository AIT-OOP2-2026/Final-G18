"""感想ファイルを返す API。

機能: D7 感想ファイルの書き出し（担当D）
設計: docs/DESIGN.md 10.7、14.5
生成AI: 枠組みのみ
人間の確認: 未
"""

from http import HTTPStatus

from flask import Blueprint

from services.api_error import ApiError

export_reply_bp = Blueprint("export_reply", __name__)


@export_reply_bp.route("/api/rooms/<int:room_id>/reply", methods=["GET"])
def export_reply(room_id):
    raise ApiError(HTTPStatus.NOT_IMPLEMENTED, "まだ作っていない機能です。")
