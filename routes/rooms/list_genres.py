"""選べる部屋の種類を返す API。

機能: A3 部屋の増築（担当A）
設計: docs/DESIGN.md 10.4、14.2
生成AI: 枠組みのみ
人間の確認: 未
"""

from http import HTTPStatus

from flask import Blueprint

from services.api_error import ApiError

list_genres_bp = Blueprint("list_genres", __name__)


@list_genres_bp.route("/api/genres", methods=["GET"])
def list_genres():
    raise ApiError(HTTPStatus.NOT_IMPLEMENTED, "まだ作っていない機能です。")
