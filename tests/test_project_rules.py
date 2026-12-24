"""班で決めた書き方と安全の決まりを、機械で確かめるテスト。

機能: 開発の土台（決まりの自動点検）
生成AI: 全部
人間の確認: 未

決まりの元は docs/DESIGN.md の 12章（1機能1ファイル）と 15章（安全）。
"""

import re
import subprocess
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
HEADER_LABELS = ("機能:", "生成AI:", "人間の確認:")
HEADER_LINE_COUNT = 20
APP_DIRS = ("models/", "services/", "routes/", "templates/", "static/", "scripts/", "tests/")
ROOT_CODE_FILES = ("app.py", "settings.py")
CODE_SUFFIXES = (".py", ".js", ".css", ".html")

# 利用者の文章がタグとして動いてしまう書き方（15章）
UNSAFE_PATTERNS = {
    "innerHTML": re.compile(r"\binnerHTML\b"),
    "outerHTML": re.compile(r"\bouterHTML\b"),
    "insertAdjacentHTML": re.compile(r"\binsertAdjacentHTML\b"),
    "document.write": re.compile(r"\bdocument\.write(ln)?\b"),
    "eval": re.compile(r"\beval\s*\("),
    "|safe": re.compile(r"\|\s*safe\b"),
}
PRIVATE_FILE_PATTERN = re.compile(
    r"(\.(db|sqlite3?|myroom|myreply|pem|key)$)|(^|/)\.env($|\.(?!example$))|^instance/"
)
UPLOAD_DIR = "static/uploads/"
UPLOAD_PLACEHOLDER = "static/uploads/.gitkeep"

ROUTE_PATTERN = re.compile(r"^@\w+\.(?:route|get|post|put|patch|delete)\(", re.MULTILINE)
FLASK_REQUEST_PATTERN = re.compile(r"^\s*from flask import [^\n]*\brequest\b", re.MULTILINE)
IMPORT_PATTERN = re.compile(r"import\s+(?:\{([^}]*)\}\s*from\s*)?[\"'](\.{1,2}/[^\"']+)[\"']")
EXPORT_PATTERN = re.compile(r"export\s+(?:async\s+)?(?:function\*?|const|let|class)\s+(\w+)")


def missing_header_labels(text: str) -> list[str]:
    head = "\n".join(text.splitlines()[:HEADER_LINE_COUNT])
    return [label for label in HEADER_LABELS if label not in head]


def unsafe_words(text: str) -> list[str]:
    return [name for name, pattern in UNSAFE_PATTERNS.items() if pattern.search(text)]


def is_private_file(path: str) -> bool:
    if path.startswith(UPLOAD_DIR):
        return path != UPLOAD_PLACEHOLDER
    return PRIVATE_FILE_PATTERN.search(path) is not None


def broken_imports(js_file: Path) -> list[str]:
    """import 先のファイルがないものと、相手が export していない名前を返す。"""
    problems = []
    for names, target in IMPORT_PATTERN.findall(js_file.read_text(encoding="utf-8")):
        target_file = js_file.parent / target
        if not target_file.is_file():
            problems.append(f"{target} がありません")
            continue
        exported = set(EXPORT_PATTERN.findall(target_file.read_text(encoding="utf-8")))
        wanted = {name.split(" as ")[0].strip() for name in names.split(",") if name.strip()}
        problems += [f"{target} に {name} がありません" for name in sorted(wanted - exported)]
    return problems


def list_git_files(*options: str) -> list[str]:
    result = subprocess.run(
        ["git", "ls-files", "-z", *options],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=True,
    )
    return [path for path in result.stdout.split("\0") if path]


class TestCheckers(unittest.TestCase):
    """点検そのものが違反を見つけられるかを確かめる。"""

    def test_missing_header_is_found(self) -> None:
        self.assertEqual(missing_header_labels("機能: A1\n生成AI: なし\n人間の確認: 未"), [])
        self.assertEqual(missing_header_labels("機能: A1\n生成AI: なし"), ["人間の確認:"])
        too_late = "\n" * HEADER_LINE_COUNT + "機能: 生成AI: 人間の確認:"
        self.assertEqual(missing_header_labels(too_late), list(HEADER_LABELS))

    def test_unsafe_words_are_found(self) -> None:
        self.assertEqual(unsafe_words("node.innerHTML = memo;"), ["innerHTML"])
        self.assertEqual(unsafe_words("{{ memo | safe }}"), ["|safe"])
        self.assertEqual(unsafe_words("node.textContent = memo;"), [])

    def test_private_files_are_found(self) -> None:
        private_paths = (
            "instance/app.db",
            ".env",
            ".env.local",
            "a/さくら.myroom",
            "static/uploads/a.jpg",
        )
        for path in private_paths:
            with self.subTest(path=path):
                self.assertTrue(is_private_file(path))
        for path in ("static/uploads/.gitkeep", ".env.example", "static/assets/samples/sea.svg"):
            with self.subTest(path=path):
                self.assertFalse(is_private_file(path))

    def test_two_routes_in_one_file_are_counted(self) -> None:
        text = '@a_bp.route("/a")\ndef a(): ...\n\n@a_bp.get("/b")\ndef b(): ...\n'
        self.assertEqual(len(ROUTE_PATTERN.findall(text)), 2)

    def test_broken_imports_are_found(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            (root / "api.js").write_text("export async function getJson() {}\n", encoding="utf-8")
            main = root / "main.js"

            main.write_text('import { getJson } from "./api.js";\n', encoding="utf-8")
            self.assertEqual(broken_imports(main), [])

            main.write_text(
                'import {\n  getJson,\n  sendJson as send,\n} from "./api.js";\nimport "./none.js";\n',
                encoding="utf-8",
            )
            self.assertEqual(
                broken_imports(main),
                ["./api.js に sendJson がありません", "./none.js がありません"],
            )


class TestProjectRules(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        # これから追加するファイルも、コミットする前に手元で点検できるようにする
        candidates = list_git_files("--cached", "--others", "--exclude-standard")
        cls.files = [path for path in candidates if (REPO_ROOT / path).is_file()]

    def read(self, path: str) -> str:
        return (REPO_ROOT / path).read_text(encoding="utf-8")

    def code_files(self, *suffixes: str) -> list[str]:
        return [
            path
            for path in self.files
            if path.endswith(suffixes) and (path.startswith(APP_DIRS) or path in ROOT_CODE_FILES)
        ]

    def assert_no_problems(self, problems: dict[str, list[str]], how_to_fix: str) -> None:
        lines = [f"  {path}: {', '.join(found)}" for path, found in problems.items() if found]
        self.assertFalse(lines, f"\n{how_to_fix}\n" + "\n".join(lines))

    def test_code_files_have_header(self) -> None:
        targets = [path for path in self.code_files(*CODE_SUFFIXES) if self.read(path).strip()]
        self.assertTrue(targets, "点検するファイルが見つかりません。")
        self.assert_no_problems(
            {path: missing_header_labels(self.read(path)) for path in targets},
            "ファイルの先頭に「機能」「生成AI」「人間の確認」を書いてください（設計書 12.3）。",
        )

    def test_screen_code_does_not_embed_user_text_as_html(self) -> None:
        self.assert_no_problems(
            {path: unsafe_words(self.read(path)) for path in self.code_files(".js", ".html")},
            "利用者の文章は textContent で表示してください（設計書 15.1）。",
        )

    def test_private_data_is_not_in_git(self) -> None:
        found = [path for path in list_git_files() if is_private_file(path)]
        self.assertEqual(found, [], "個人の写真やデータベースが Git に入っています。")

    def test_route_file_has_only_one_api(self) -> None:
        targets = [
            path
            for path in self.code_files(".py")
            if path.startswith("routes/") and not path.endswith("__init__.py")
        ]
        counts = {path: len(ROUTE_PATTERN.findall(self.read(path))) for path in targets}
        self.assert_no_problems(
            {path: [f"API が {count} 個"] for path, count in counts.items() if count != 1},
            "routes/ は1ファイルに API を1つだけ書いてください（設計書 12.1）。",
        )

    def test_services_do_not_use_flask_request(self) -> None:
        self.assert_no_problems(
            {
                path: ["request を使っています"]
                for path in self.code_files(".py")
                if path.startswith("services/") and FLASK_REQUEST_PATTERN.search(self.read(path))
            },
            "services/ では request を使わず、値を引数で受け取ってください（設計書 12.1）。",
        )

    def test_javascript_imports_exist(self) -> None:
        self.assert_no_problems(
            {path: broken_imports(REPO_ROOT / path) for path in self.code_files(".js")},
            "import のファイル名か、相手の export を確かめてください。",
        )


if __name__ == "__main__":
    unittest.main()
