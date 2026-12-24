"""振り返りページを表示する。

機能: S4 3ページの骨組み
生成AI: 全部
人間の確認: 未
"""

from flask import Blueprint, render_template

review_page_bp = Blueprint("review_page", __name__)


@review_page_bp.route("/review", methods=["GET"])
def review_page():
    return render_template("review.html")
