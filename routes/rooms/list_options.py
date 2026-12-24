"""選べる壁紙・時計・アバターを返す API。

機能: B5 壁紙と時計（担当B）
設計: docs/DESIGN.md 10.5、14.3
生成AI: 枠組みのみ
人間の確認: 未
"""

from http import HTTPStatus

from flask import Blueprint

from services.api_error import ApiError

list_options_bp = Blueprint("list_options", __name__)


@list_options_bp.route("/api/options", methods=["GET"])
def list_options():
    raise ApiError(HTTPStatus.NOT_IMPLEMENTED, "まだ作っていない機能です。")
