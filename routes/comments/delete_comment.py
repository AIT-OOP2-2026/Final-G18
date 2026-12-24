"""コメントを消す API。

機能: A6 コメント（担当A）
設計: docs/DESIGN.md 10.4、14.2
生成AI: 枠組みのみ
人間の確認: 未
"""

from http import HTTPStatus

from flask import Blueprint

from services.api_error import ApiError

delete_comment_bp = Blueprint("delete_comment", __name__)


@delete_comment_bp.route("/api/comments/<int:comment_id>", methods=["DELETE"])
def delete_comment(comment_id):
    raise ApiError(HTTPStatus.NOT_IMPLEMENTED, "まだ作っていない機能です。")
