"""アプリの入り口。python app.py で起動する。

機能: S1 起動とデータベース接続
生成AI: 全部
人間の確認: 未
"""

from http import HTTPStatus

from flask import Flask, jsonify, request
from werkzeug.exceptions import HTTPException

from models import db, initialize_database
from routes import blueprints
from services.api_error import ApiError
from services.seed import seed_initial_room
from settings import DATABASE_PATH, HOST, MAX_CONTENT_LENGTH, PORT

API_PREFIX = "/api/"
HTTP_ERROR_MESSAGES = {
    HTTPStatus.BAD_REQUEST: "送られた内容を読み取れません。",
    HTTPStatus.NOT_FOUND: "対象が見つかりません。",
    HTTPStatus.METHOD_NOT_ALLOWED: "この操作はできません。",
    HTTPStatus.REQUEST_ENTITY_TOO_LARGE: "ファイルが大きすぎます。30MBまでにしてください。",
    HTTPStatus.UNSUPPORTED_MEDIA_TYPE: "送られた内容の形式が正しくありません。",
    HTTPStatus.INTERNAL_SERVER_ERROR: "サーバーでエラーが起きました。ターミナルの表示を確認してください。",
}


def create_app(database_path=DATABASE_PATH):
    app = Flask(__name__)
    app.config["MAX_CONTENT_LENGTH"] = MAX_CONTENT_LENGTH

    initialize_database(database_path)
    with db.connection_context():
        seed_initial_room()

    for blueprint in blueprints:
        app.register_blueprint(blueprint)

    @app.before_request
    def open_database():
        db.connect(reuse_if_open=True)

    @app.teardown_request
    def close_database(_error):
        db.close()

    @app.errorhandler(ApiError)
    def handle_api_error(error):
        return jsonify(error.to_dict()), error.status

    @app.errorhandler(HTTPException)
    def handle_http_error(error):
        # 画面側は API の失敗を必ず JSON で受け取る（設計書 10.1）
        if not request.path.startswith(API_PREFIX):
            return error
        return jsonify({"error": HTTP_ERROR_MESSAGES.get(error.code, error.name)}), error.code

    return app


if __name__ == "__main__":
    create_app().run(host=HOST, port=PORT, debug=True)
