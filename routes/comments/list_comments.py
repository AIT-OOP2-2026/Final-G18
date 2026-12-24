"""枠のコメントを返す API。

機能: A6 コメント（担当A）
設計: docs/DESIGN.md 10.4、14.2
生成AI: 枠組みのみ
人間の確認: 未
"""

from http import HTTPStatus

from flask import Blueprint

from services.api_error import ApiError

list_comments_bp = Blueprint("list_comments", __name__)


@list_comments_bp.route("/api/slots/<int:slot_id>/comments", methods=["GET"])
def list_comments(slot_id):
    raise ApiError(HTTPStatus.NOT_IMPLEMENTED, "まだ作っていない機能です。")
