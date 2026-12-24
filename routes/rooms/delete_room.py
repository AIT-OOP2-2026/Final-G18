"""部屋を削除する API。

機能: A4 部屋の削除（担当A）
設計: docs/DESIGN.md 10.4、14.2
生成AI: 枠組みのみ
人間の確認: 未
"""

from http import HTTPStatus

from flask import Blueprint

from services.api_error import ApiError

delete_room_bp = Blueprint("delete_room", __name__)


@delete_room_bp.route("/api/rooms/<int:room_id>", methods=["DELETE"])
def delete_room(room_id):
    raise ApiError(HTTPStatus.NOT_IMPLEMENTED, "まだ作っていない機能です。")
