"""地図にピンを立てる API。

機能: B7 地図のピン（担当B）
設計: docs/DESIGN.md 10.5、14.3
生成AI: 枠組みのみ
人間の確認: 未
"""

from http import HTTPStatus

from flask import Blueprint

from services.api_error import ApiError

add_pin_bp = Blueprint("add_pin", __name__)


@add_pin_bp.route("/api/rooms/<int:room_id>/pins", methods=["POST"])
def add_pin(room_id):
    raise ApiError(HTTPStatus.NOT_IMPLEMENTED, "まだ作っていない機能です。")
