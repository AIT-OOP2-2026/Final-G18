"""部屋の見た目を変える API。

機能: B5 壁紙と時計（担当B）
設計: docs/DESIGN.md 10.5、14.3
生成AI: 枠組みのみ
人間の確認: 未
"""

from http import HTTPStatus

from flask import Blueprint

from services.api_error import ApiError

update_settings_bp = Blueprint("update_settings", __name__)


@update_settings_bp.route("/api/rooms/<int:room_id>/settings", methods=["PATCH"])
def update_settings(room_id):
    raise ApiError(HTTPStatus.NOT_IMPLEMENTED, "まだ作っていない機能です。")
