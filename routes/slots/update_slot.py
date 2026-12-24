"""枠の編集を受け付ける API。

機能: C2 枠の編集（担当C）
設計: docs/DESIGN.md 10.6、14.4
生成AI: 枠組みのみ
人間の確認: 未
"""

from http import HTTPStatus

from flask import Blueprint

from services.api_error import ApiError

update_slot_bp = Blueprint("update_slot", __name__)


@update_slot_bp.route("/api/slots/<int:slot_id>", methods=["PUT"])
def update_slot(slot_id):
    raise ApiError(HTTPStatus.NOT_IMPLEMENTED, "まだ作っていない機能です。")
