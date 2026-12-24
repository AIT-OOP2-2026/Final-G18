"""部屋ファイルを読み込む API。

機能: D3 部屋ファイルの読み込み（担当D）
設計: docs/DESIGN.md 10.7、14.5
生成AI: 枠組みのみ
人間の確認: 未
"""

from http import HTTPStatus

from flask import Blueprint

from services.api_error import ApiError

import_room_bp = Blueprint("import_room", __name__)


@import_room_bp.route("/api/rooms/import", methods=["POST"])
def import_room():
    raise ApiError(HTTPStatus.NOT_IMPLEMENTED, "まだ作っていない機能です。")
