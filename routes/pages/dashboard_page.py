"""トップページを表示する。

機能: S4 3ページの骨組み
生成AI: 全部
人間の確認: 未
"""

from flask import Blueprint, render_template

from models import Room

dashboard_page_bp = Blueprint("dashboard_page", __name__)


@dashboard_page_bp.route("/", methods=["GET"])
def dashboard_page():
    return render_template("dashboard.html", initial_room=Room.get(Room.is_initial))
