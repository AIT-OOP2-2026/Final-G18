"""見学専用の部屋の編集を止める。

機能: S5 通信、エラー表示、編集禁止の判定
生成AI: 全部
人間の確認: 未
"""

from http import HTTPStatus

from services.api_error import ApiError


def require_editable(room):
    if room.is_imported:
        raise ApiError(HTTPStatus.FORBIDDEN, "見学専用の部屋は編集できません。")
