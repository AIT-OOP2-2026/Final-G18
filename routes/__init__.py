"""全部の画面と API の登録。ベースで登録を済ませ、各担当がここを直さなくて済むようにする。

機能: S1 起動とデータベース接続
生成AI: 全部
人間の確認: 未
"""

from .comments.add_comment import add_comment_bp
from .comments.delete_comment import delete_comment_bp
from .comments.list_comments import list_comments_bp
from .files.export_reply import export_reply_bp
from .files.export_room import export_room_bp
from .files.import_reply import import_reply_bp
from .files.import_room import import_room_bp
from .files.save_thumbnail import save_thumbnail_bp
from .images.upload_image import upload_image_bp
from .links.list_links import list_links_bp
from .pages.dashboard_page import dashboard_page_bp
from .pages.review_page import review_page_bp
from .pages.room_page import room_page_bp
from .pins.add_pin import add_pin_bp
from .pins.delete_pin import delete_pin_bp
from .reactions.list_reactions import list_reactions_bp
from .reactions.toggle_reaction import toggle_reaction_bp
from .review.search_slots import search_slots_bp
from .rooms.create_room import create_room_bp
from .rooms.delete_room import delete_room_bp
from .rooms.get_room import get_room_bp
from .rooms.list_genres import list_genres_bp
from .rooms.list_options import list_options_bp
from .rooms.list_rooms import list_rooms_bp
from .rooms.update_settings import update_settings_bp
from .slots.update_slot import update_slot_bp

blueprints = [
    add_comment_bp,
    delete_comment_bp,
    list_comments_bp,
    export_reply_bp,
    export_room_bp,
    import_reply_bp,
    import_room_bp,
    save_thumbnail_bp,
    upload_image_bp,
    list_links_bp,
    dashboard_page_bp,
    review_page_bp,
    room_page_bp,
    add_pin_bp,
    delete_pin_bp,
    list_reactions_bp,
    toggle_reaction_bp,
    search_slots_bp,
    create_room_bp,
    delete_room_bp,
    get_room_bp,
    list_genres_bp,
    list_options_bp,
    list_rooms_bp,
    update_settings_bp,
    update_slot_bp,
]
