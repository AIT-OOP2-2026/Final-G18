"""起動、3ページ、部屋データの取得の通しテスト。

機能: S1〜S5 共通
生成AI: 全部
人間の確認: 未
"""

import re
from http import HTTPStatus
from pathlib import Path

from app import create_app
from models import Comment, MapPin, Reaction, Room, Slot, db
from models.slot import STATUS_DONE, STATUS_PLANNED, STATUS_SAMPLE
from services.api_error import ApiError
from services.edit_guard import require_editable
from services.room_factory import create_room
from settings import HOST, MAX_CONTENT_LENGTH
from tests.app_test_case import AppTestCase

DESIGN_PATH = Path(__file__).resolve().parent.parent / "docs" / "DESIGN.md"
API_ROW_PATTERN = re.compile(r"^\| [^|]+ \| (GET|POST|PUT|PATCH|DELETE) \| `(/[^`]*)` \|", re.MULTILINE)
UNKNOWN_ID = 99999
STUDY_SLOT_COUNT = 6


class TestStartup(AppTestCase):
    def test_five_tables_are_created(self):
        self.assertEqual(set(db.get_tables()), {"room", "slot", "comment", "reaction", "map_pin"})

    def test_starting_twice_keeps_one_study(self):
        room = self.initial_room()
        room.title = "名前を変えた書斎"
        room.save()

        create_app(self.database_path)

        self.assertEqual([r.title for r in Room.select()], ["名前を変えた書斎"])
        self.assertEqual(Slot.select().count(), STUDY_SLOT_COUNT)

    def test_app_is_open_only_to_this_computer(self):
        self.assertEqual(HOST, "127.0.0.1")

    def test_deleting_room_deletes_related_data(self):
        room = create_room("消す部屋", "cafe")
        slot = room.slots.get()
        Comment.create(slot=slot, author_name="さくら", body="いいね", slot_title="")
        Reaction.create(slot=slot, author_name="さくら", kind="like")
        MapPin.create(room=room, slot=slot, place_name="駅前", x_percent=1, y_percent=2)

        room.delete_instance()

        self.assertEqual(Slot.select().count(), STUDY_SLOT_COUNT)
        for model in (Comment, Reaction, MapPin):
            with self.subTest(model=model.__name__):
                self.assertEqual(model.select().count(), 0)


class TestPages(AppTestCase):
    def test_three_pages_open(self):
        for url in ("/", f"/rooms/{self.initial_room().id}", "/review"):
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, HTTPStatus.OK)
                self.assertIn("Hello World", response.text)

    def test_unknown_room_page_is_not_found(self):
        self.assertEqual(self.client.get(f"/rooms/{UNKNOWN_ID}").status_code, HTTPStatus.NOT_FOUND)

    def test_room_title_is_escaped(self):
        room = self.initial_room()
        room.title = "<script>alert(1)</script>"
        room.save()
        page = self.client.get(f"/rooms/{room.id}").text
        self.assertNotIn("<script>alert(1)", page)
        self.assertIn("&lt;script&gt;alert(1)", page)


class TestGetRoom(AppTestCase):
    def get_detail(self):
        response = self.client.get(f"/api/rooms/{self.initial_room().id}")
        self.assertEqual(response.status_code, HTTPStatus.OK)
        return response.get_json()

    def test_initial_study_has_six_samples(self):
        detail = self.get_detail()
        self.assertEqual(detail["room"]["filled_count"], 0)
        self.assertEqual(detail["room"]["slot_count"], STUDY_SLOT_COUNT)
        self.assertEqual({slot["status"] for slot in detail["slots"]}, {STATUS_SAMPLE})
        self.assertFalse(detail["can_create_room"])

        book = next(slot for slot in detail["slots"] if slot["slot_key"] == "favorite_book")
        self.assertEqual(book["wall"], "front")
        self.assertEqual(book["tags"], ["建築", "本"])
        self.assertTrue(book["has_knowledge"])
        self.assertFalse(book["has_experience"])

    def test_feedback_is_counted_by_kind(self):
        slot = self.initial_room().slots.get()
        for author in ("さくら", "ゆうた"):
            Reaction.create(slot=slot, author_name=author, kind="like")
        Comment.create(slot=slot, author_name="さくら", body="いいね", slot_title=slot.title)

        result = next(item for item in self.get_detail()["slots"] if item["id"] == slot.id)
        self.assertEqual(result["comment_count"], 1)
        self.assertEqual(
            result["reaction_counts"], {"like": 2, "want_to_go": 0, "learned": 0, "been_there": 0}
        )

    def test_room_can_be_added_after_all_six_are_filled(self):
        slots = list(self.initial_room().slots)
        for slot in slots[:-1]:
            slot.status = STATUS_DONE
            slot.save()
        self.assertFalse(self.get_detail()["can_create_room"])

        slots[-1].status = STATUS_PLANNED
        slots[-1].save()
        detail = self.get_detail()
        self.assertTrue(detail["can_create_room"])
        self.assertEqual(detail["room"]["filled_count"], STUDY_SLOT_COUNT)

    def test_planned_slot_is_not_an_experience(self):
        slot = self.initial_room().slots.get()
        slot.status = STATUS_PLANNED
        self.assertNotEqual(slot.memo, "")
        self.assertFalse(slot.has_experience())


class TestErrors(AppTestCase):
    def test_api_errors_are_json(self):
        cases = [
            ("GET", f"/api/rooms/{UNKNOWN_ID}", HTTPStatus.NOT_FOUND, "部屋が見つかりません。"),
            ("GET", "/api/nothing", HTTPStatus.NOT_FOUND, "対象が見つかりません。"),
            ("PUT", "/api/rooms/1", HTTPStatus.METHOD_NOT_ALLOWED, "この操作はできません。"),
        ]
        for method, url, status, message in cases:
            with self.subTest(method=method, url=url):
                response = self.client.open(url, method=method)
                self.assertEqual(response.status_code, status)
                self.assertEqual(response.get_json(), {"error": message})

    def test_field_is_added_only_when_given(self):
        self.assertEqual(ApiError(400, "だめ").to_dict(), {"error": "だめ"})
        self.assertEqual(ApiError(400, "だめ", "title").to_dict(), {"error": "だめ", "field": "title"})

    def test_imported_room_is_not_editable(self):
        room = self.initial_room()
        require_editable(room)
        room.is_imported = True
        with self.assertRaises(ApiError) as caught:
            require_editable(room)
        self.assertEqual(caught.exception.status, HTTPStatus.FORBIDDEN)

    def test_upload_limit_is_set(self):
        self.assertEqual(self.app.config["MAX_CONTENT_LENGTH"], MAX_CONTENT_LENGTH)


class TestRoutesMatchDesign(AppTestCase):
    """設計書 10.2 の一覧と、登録した URL が同じかを確かめる。"""

    def test_registered_urls_match_design(self):
        designed = set(API_ROW_PATTERN.findall(DESIGN_PATH.read_text(encoding="utf-8")))
        registered = {
            (method, re.sub(r"<int:", "<", rule.rule))
            for rule in self.app.url_map.iter_rules()
            if rule.endpoint != "static"
            for method in rule.methods - {"HEAD", "OPTIONS"}
        }
        self.assertTrue(designed, "設計書から API の一覧を読み取れません。")
        self.assertEqual(registered, designed)
