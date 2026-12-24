"""部屋の中のつながりを返す API。

機能: C4 つながりの計算（担当C）
設計: docs/DESIGN.md 10.6、14.4
生成AI: 枠組みのみ
人間の確認: 未
"""

from http import HTTPStatus

from flask import Blueprint

from services.api_error import ApiError

list_links_bp = Blueprint("list_links", __name__)


@list_links_bp.route("/api/rooms/<int:room_id>/links", methods=["GET"])
def list_links(room_id):
    raise ApiError(HTTPStatus.NOT_IMPLEMENTED, "まだ作っていない機能です。")
