"""部屋ページを表示する。

機能: S4 3ページの骨組み
生成AI: 全部
人間の確認: 未
"""

from http import HTTPStatus

from flask import Blueprint, abort, render_template

from models import Room

room_page_bp = Blueprint("room_page", __name__)


@room_page_bp.route("/rooms/<int:room_id>", methods=["GET"])
def room_page(room_id):
    room = Room.get_or_none(Room.id == room_id)
    if room is None:
        abort(HTTPStatus.NOT_FOUND, "部屋が見つかりません。")
    return render_template("room.html", room=room)
