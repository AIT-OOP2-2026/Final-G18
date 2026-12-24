"""番号でデータを探し、なければ 404 にする。

機能: S5 通信、エラー表示、編集禁止の判定
生成AI: 全部
人間の確認: 未
"""

from http import HTTPStatus

from services.api_error import ApiError


def find_or_404(model, record_id, message):
    record = model.get_or_none(model.id == record_id)
    if record is None:
        raise ApiError(HTTPStatus.NOT_FOUND, message)
    return record
