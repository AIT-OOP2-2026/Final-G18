"""リアクションを付ける・外す API。

機能: A7 リアクション（担当A）
設計: docs/DESIGN.md 10.4、14.2
生成AI: 枠組みのみ
人間の確認: 未
"""

from http import HTTPStatus

from flask import Blueprint

from services.api_error import ApiError

toggle_reaction_bp = Blueprint("toggle_reaction", __name__)


@toggle_reaction_bp.route("/api/slots/<int:slot_id>/reactions", methods=["POST"])
def toggle_reaction(slot_id):
    raise ApiError(HTTPStatus.NOT_IMPLEMENTED, "まだ作っていない機能です。")
