"""部屋の一覧を返す API。

機能: A1 部屋の一覧（担当A）
設計: docs/DESIGN.md 10.4、14.2
生成AI: 枠組みのみ
人間の確認: 未
"""

from http import HTTPStatus

from flask import Blueprint

from services.api_error import ApiError

list_rooms_bp = Blueprint("list_rooms", __name__)


@list_rooms_bp.route("/api/rooms", methods=["GET"])
def list_rooms():
    raise ApiError(HTTPStatus.NOT_IMPLEMENTED, "まだ作っていない機能です。")
