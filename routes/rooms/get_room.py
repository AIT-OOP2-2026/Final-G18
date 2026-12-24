"""部屋1つ分のデータを返す API。

機能: S3 部屋データの取得
生成AI: 全部
人間の確認: 未
"""

from flask import Blueprint, jsonify

from models import Room
from services.find_or_404 import find_or_404
from services.room_detail import build_room_detail

get_room_bp = Blueprint("get_room", __name__)


@get_room_bp.route("/api/rooms/<int:room_id>", methods=["GET"])
def get_room(room_id):
    room = find_or_404(Room, room_id, "部屋が見つかりません。")
    return jsonify(build_room_detail(room))
