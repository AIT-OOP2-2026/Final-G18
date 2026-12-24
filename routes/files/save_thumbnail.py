"""一覧に出す小さい画像を保存する API。

機能: D6 サムネイルの保存（担当D）
設計: docs/DESIGN.md 10.7、14.5
生成AI: 枠組みのみ
人間の確認: 未
"""

from http import HTTPStatus

from flask import Blueprint

from services.api_error import ApiError

save_thumbnail_bp = Blueprint("save_thumbnail", __name__)


@save_thumbnail_bp.route("/api/rooms/<int:room_id>/thumbnail", methods=["POST"])
def save_thumbnail(room_id):
    raise ApiError(HTTPStatus.NOT_IMPLEMENTED, "まだ作っていない機能です。")
