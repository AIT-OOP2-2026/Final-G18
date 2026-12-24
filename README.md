# MyMemoryRoom（仮）

授業や本で知ったこと（知識）と、行った・食べた・作ったこと（体験）を部屋に飾ると、同じタグのつながりが光って見える Web アプリです。

今は土台だけができています。各機能はこれから作ります。

- 何を作るか：[docs/DESIGN.md](docs/DESIGN.md)
- いつ、誰が、どの順に作るか：[docs/PLAN.md](docs/PLAN.md)
- 画面のイメージ：[docs/gui/](docs/gui/)

## 準備（最初の1回）

Python 3.14.4 が必要です（班の全員と CI で同じ版に固定しています）。

```bash
git clone https://github.com/AIT-OOP2-2026/Final-G18.git
cd Final-G18
python -m venv .venv
```

仮想環境に入ります。

```bash
# Mac
source .venv/bin/activate
# Windows（PowerShell）
.venv\Scripts\Activate.ps1
```

必要な部品を入れます。

```bash
python -m pip install -r requirements.txt -r requirements-dev.txt
```

## 起動

```bash
python app.py
```

ブラウザで <http://127.0.0.1:8080> を開きます。最初の起動で、見本入りの「知の書斎」が自動で作られます。

自分のデータは `instance/my_memory_room.db` と `static/uploads/` に入ります。どちらも GitHub には載りません。

## テスト

```bash
python -m unittest discover -s tests -v
```

## 機能を作るとき

1. `main` から `feat/機能のID-内容` のブランチを作る。例：`feat/c2-slot-editor`
2. 自分の機能のファイルを探す。登録は済んでいるので、そのファイルの中だけを書けばよい（[設計書 12章](docs/DESIGN.md)）
3. テストを書き、設計書14章の「できた条件」を確かめる
4. `main` へのプルリクエストを出し、作った人以外の1人に承認してもらう。1つのプルリクエストには1つの変更だけを入れる

プルリクエストを出すと、テストと Gemini のレビューが自動で動きます。Gemini の指摘は間違っていることもあるので、直すかどうかは自分たちで決めます。

個人の写真、`.env`、`.myroom` ファイルは、GitHub に載せないでください。
