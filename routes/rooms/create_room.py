"""新しい部屋を作る API。

機能: A3 部屋の増築（担当A）
設計: docs/DESIGN.md 10.4、14.2
生成AI: 枠組みのみ
人間の確認: 未
"""

from http import HTTPStatus

from flask import Blueprint

from services.api_error import ApiError

create_room_bp = Blueprint("create_room", __name__)


@create_room_bp.route("/api/rooms", methods=["POST"])
def create_room():
    raise ApiError(HTTPStatus.NOT_IMPLEMENTED, "まだ作っていない機能です。")
