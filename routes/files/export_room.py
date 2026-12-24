"""部屋ファイルを返す API。

機能: D2 部屋ファイルの書き出し（担当D）
設計: docs/DESIGN.md 10.7、14.5
生成AI: 枠組みのみ
人間の確認: 未
"""

from http import HTTPStatus

from flask import Blueprint

from services.api_error import ApiError

export_room_bp = Blueprint("export_room", __name__)


@export_room_bp.route("/api/rooms/<int:room_id>/export", methods=["GET"])
def export_room(room_id):
    raise ApiError(HTTPStatus.NOT_IMPLEMENTED, "まだ作っていない機能です。")
