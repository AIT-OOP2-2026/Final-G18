"""全部の部屋から思い出を探す API。

機能: A5 振り返り（担当A）
設計: docs/DESIGN.md 10.4、14.2
生成AI: 枠組みのみ
人間の確認: 未
"""

from http import HTTPStatus

from flask import Blueprint

from services.api_error import ApiError

search_slots_bp = Blueprint("search_slots", __name__)


@search_slots_bp.route("/api/review", methods=["GET"])
def search_slots():
    raise ApiError(HTTPStatus.NOT_IMPLEMENTED, "まだ作っていない機能です。")
