"""写真を受け取って保存する API。

機能: D1 画像の縮小とアップロード（担当D）
設計: docs/DESIGN.md 10.7、14.5
生成AI: 枠組みのみ
人間の確認: 未
"""

from http import HTTPStatus

from flask import Blueprint

from services.api_error import ApiError

upload_image_bp = Blueprint("upload_image", __name__)


@upload_image_bp.route("/api/images", methods=["POST"])
def upload_image():
    raise ApiError(HTTPStatus.NOT_IMPLEMENTED, "まだ作っていない機能です。")
