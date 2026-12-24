"""枠にコメントを付ける API。

機能: A6 コメント（担当A）
設計: docs/DESIGN.md 10.4、14.2
生成AI: 枠組みのみ
人間の確認: 未
"""

from http import HTTPStatus

from flask import Blueprint

from services.api_error import ApiError

add_comment_bp = Blueprint("add_comment", __name__)


@add_comment_bp.route("/api/slots/<int:slot_id>/comments", methods=["POST"])
def add_comment(slot_id):
    raise ApiError(HTTPStatus.NOT_IMPLEMENTED, "まだ作っていない機能です。")
