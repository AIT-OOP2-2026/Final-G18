"""部屋の定義ファイルと見本が、設計書 7章の決まりを守っているかのテスト。

機能: S2 見本書斎の自動作成
生成AI: 全部
人間の確認: 未
"""

import json
import unittest
from itertools import combinations

from services.api_error import ApiError
from services.options import AVATARS, CLOCKS, WALLPAPERS, option_image
from services.room_template import ROOM_TEMPLATES, load_room_template
from settings import BASE_DIR, CONFIG_DIR

WALL_NAMES = {"front", "left", "right"}
FIXED_PARTS = ("clock", "map", "board", "door")
MAX_PERCENT = 100


def is_overlapping(a, b):
    return (
        a["left"] < b["left"] + b["width"]
        and b["left"] < a["left"] + a["width"]
        and a["top"] < b["top"] + b["height"]
        and b["top"] < a["top"] + a["height"]
    )


class TestRoomTemplates(unittest.TestCase):
    def walls(self):
        for template in ROOM_TEMPLATES.values():
            for wall_name, wall in template.walls.items():
                boxes = [*wall["slots"], *(wall[part] for part in FIXED_PARTS if part in wall)]
                yield f"{template.genre}/{wall_name}", wall, boxes

    def assert_image_exists(self, url):
        self.assertTrue((BASE_DIR / url.lstrip("/")).is_file(), f"画像がありません: {url}")

    def test_study_and_cafe_have_three_walls(self):
        self.assertEqual(set(ROOM_TEMPLATES), {"study", "cafe"})
        for template in ROOM_TEMPLATES.values():
            self.assertEqual(set(template.walls), WALL_NAMES)

    def test_boxes_are_inside_the_stage(self):
        for name, _, boxes in self.walls():
            for box in boxes:
                with self.subTest(wall=name, box=box):
                    self.assertGreaterEqual(min(box["left"], box["top"]), 0)
                    self.assertGreater(min(box["width"], box["height"]), 0)
                    self.assertLessEqual(box["left"] + box["width"], MAX_PERCENT)
                    self.assertLessEqual(box["top"] + box["height"], MAX_PERCENT)

    def test_boxes_do_not_overlap(self):
        for name, _, boxes in self.walls():
            for a, b in combinations(boxes, 2):
                with self.subTest(wall=name, a=a, b=b):
                    self.assertFalse(is_overlapping(a, b))

    def test_overlap_check_finds_overlap(self):
        a = {"left": 0, "top": 0, "width": 10, "height": 10}
        self.assertTrue(is_overlapping(a, {**a, "left": 9}))
        self.assertFalse(is_overlapping(a, {**a, "left": 10}))

    def test_slot_keys_are_unique(self):
        for template in ROOM_TEMPLATES.values():
            keys = template.slot_keys()
            self.assertEqual(len(keys), len(set(keys)))

    def test_all_images_exist(self):
        for _, wall, _ in self.walls():
            self.assert_image_exists(wall["background"])
        for option in [*WALLPAPERS, *CLOCKS, *AVATARS]:
            self.assert_image_exists(option["image"])

    def test_default_wallpapers_can_be_selected(self):
        for template in ROOM_TEMPLATES.values():
            self.assertTrue(option_image(WALLPAPERS, template.default_wallpaper))

    def test_samples_fill_the_study(self):
        samples = json.loads((CONFIG_DIR / "samples.json").read_text(encoding="utf-8"))
        study = load_room_template("study")
        self.assertEqual({sample["slot_key"] for sample in samples}, set(study.slot_keys()))
        for sample in samples:
            self.assert_image_exists(sample["image"])

    def test_unknown_names_are_rejected(self):
        with self.assertRaises(ApiError) as caught:
            load_room_template("../study")
        self.assertEqual(caught.exception.field, "genre")
        with self.assertRaises(ValueError):
            load_room_template("study").find_slot("nothing")
        with self.assertRaises(ValueError):
            option_image(WALLPAPERS, "nothing")


if __name__ == "__main__":
    unittest.main()
