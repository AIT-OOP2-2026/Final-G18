# 詳細設計書：一人称思い出ルーム（仮称 MyMemoryRoom）

> - AI生成: この文書は Claude Code が作成した。もとにしたのは、班で検討した Gemini のチャット、第12回資料、作成者の回答。
> - 人間の確認: **未**（班で読み合わせたら、日付と確認者をここに書く）
> - 作業の順番と日程は [PLAN.md](PLAN.md) に分けている。

## 目次

1. [何を作るか](#1-何を作るか)
2. [言葉の定義](#2-言葉の定義)
3. [決まったことと、班で確認すること](#3-決まったことと班で確認すること)
4. [使う人の体験とデモ動画](#4-使う人の体験とデモ動画)
5. [機能一覧](#5-機能一覧)
6. [画面設計](#6-画面設計)
7. [部屋の定義ファイル](#7-部屋の定義ファイル)
8. [データベース設計](#8-データベース設計)
9. [つながりの計算](#9-つながりの計算)
10. [Web API](#10-web-api)
11. [受け渡しファイルの形式](#11-受け渡しファイルの形式)
12. [ファイル構成](#12-ファイル構成)
13. [画面側の部品どうしの連携](#13-画面側の部品どうしの連携)
14. [機能ごとの詳細](#14-機能ごとの詳細)
15. [安全とプライバシー](#15-安全とプライバシー)
16. [エラーの扱い](#16-エラーの扱い)
17. [テスト](#17-テスト)
18. [授業要件との対応](#18-授業要件との対応)
19. [作らないものと、分かっている制限](#19-作らないものと分かっている制限)

読み方：全員が 1〜6 章と 12〜13 章を読む。残りは、自分の担当に関係する所だけ読めばよい。

---

## 1. 何を作るか

### 1.1 一文で言うと

**授業や本で知ったこと（知識）と、実際に行った・食べた・作ったこと（体験）を部屋に飾ると、2つのつながりが光って見えるWebアプリ。**

### 1.2 誰の、どんな困りごとか

| 項目 | 内容 |
|---|---|
| 使う人 | 写真は撮るが見返さない学生。まずは班員自身を想定する |
| 困りごと | 写真はスマホに、学んだことはノートに残り、別々のまま忘れてしまう |
| 解決のしかた | 写真と知識メモを同じ部屋に飾り、同じタグの物どうしを光らせる |
| 使った後の変化 | 「あの授業の話は、あの時見た物のことだったのか」と気づける |

### 1.3 優先順位

迷ったら、上の行を優先する。

1. **知識と体験のつながりが見える**（主役。デモ動画の山場）
2. 見本を自分の思い出に入れ替え、振り返れる
3. 部屋を画像とデータファイルで外に出せる
4. 友達の部屋を見学し、コメントとリアクションを付けられる
5. 部屋の見た目を変えられる（壁紙・時計・アバター・地図）

### 1.4 完成の条件

次の操作が、エラーなしで続けて行えたら完成とする。

1. 初めて起動すると、見本が6つ入った書斎が表示される。
2. 知識ボードで「建築」を選ぶと、本と額縁が光る。
3. 見本を自分の写真とメモに入れ替えられ、再起動後も残っている。
4. 知識の枠と体験の枠に同じタグを付けて保存すると、「つながりました」と表示される。
5. 書斎の6枠を入れ替えると、カフェの部屋を作れるようになる。
6. 今見ている壁を PNG 画像で保存できる。
7. 部屋を `.myroom` ファイルに書き出し、読み込むと見学専用の部屋として開ける。

### 1.5 作らないもの

- 3D表示、家具の自由な配置（枠の位置は固定）
- ログインとユーザー管理
- インターネット上での公開やリアルタイムの共有。受け渡しはファイルで行う
- ゴールやクリア。増築を続けられるだけで、終わりは作らない

---

## 2. 言葉の定義

班内での会話、コード、画面で同じ言葉を使う。

| 言葉 | コード上の名前 | 意味 |
|---|---|---|
| 部屋 | `Room` | 正面・左・右の3つの壁を持つ1つの空間 |
| ジャンル | `genre` | 部屋の種類。`study`（書斎）と `cafe`（カフェ） |
| 壁 | `wall` | `front`（正面）、`left`（左）、`right`（右） |
| 枠 | `Slot` | 写真やメモを飾れる決まった場所。額縁、PC画面、本など |
| 枠の状態 | `status` | 下の表の4種類 |
| 体験メモ | `memo` | 行った・食べた・作ったことの記録 |
| 知識メモ | `knowledge_note` | 授業や本で知ったことの記録 |
| タグ | `tags` | 枠に付ける短い言葉。1枠に5個まで |
| **つながり** | `TagLink` | 同じタグを持つ枠の集まり |
| **つながった** | `is_connected` | そのタグに、知識の枠と体験の枠が別々に1つ以上ある状態 |
| 増築 | `create_room` | 新しい部屋を作ること |
| 見学専用の部屋 | `is_imported = true` | 友達のファイルから読み込んだ部屋。中身は編集できない |
| 部屋ファイル | `.myroom` | 部屋を友達に渡すファイル |
| 感想ファイル | `.myreply` | 見学した部屋へのコメントとリアクションを返すファイル |

### 枠の状態

| 状態 | 画面での呼び方 | 見た目 | 次に変われる状態 |
|---|---|---|---|
| `sample` | 見本 | 点線の枠と「見本」の札 | `planned`、`done` |
| `empty` | 空き | 点線の枠と「＋」 | `planned`、`done` |
| `planned` | 予定 | 半透明と青い破線 | `done` |
| `done` | 体験済み | 額縁つきの写真 | `planned` |

- `sample` は最初の書斎だけ、`empty` は増築した部屋だけで使う。
- 一度入れ替えた枠は `sample` や `empty` に戻せない。書斎を一度埋めれば、増築できる状態がずっと続く。

### 「知識」と「体験」の見分け方

枠の種類は選ばせない。**どちらのメモが書かれているか**で決まる。

| 印 | 条件 |
|---|---|
| 「知」 | 知識メモが空でない |
| 「体」 | 体験メモが空でなく、状態が `done` か `sample` |

- 両方のメモがあれば、両方の印が付く。
- `planned` はまだ体験していないので「体」は付かない。知識メモがあれば「知」は付く。

---

## 3. 決まったことと、班で確認すること

### 3.1 決まったこと

| 番号 | 決定 | 理由 |
|---|---|---|
| 決1 | 主役は「知識と体験がつながる」 | 作成者の選択。他の写真アプリとの違いになる |
| 決2 | つながりは同じタグで光らせる | 専用の表がいらず、3週間に収まる |
| 決3 | 増築の条件は最初の書斎だけ | 作成者の選択。書斎の6枠が見本でなくなれば、以後は自由に作れる |
| 決4 | 友達の部屋は見学専用 | 自分の記録と混ざらない |
| 決5 | 枠ごとにコメントとリアクションを付けられる | 作成者の追加要望。見学専用の部屋にも付けられる |
| 決6 | ベースは全機能に関わる `app.py` などの共通ファイルまで | 各担当が自分の機能を自分で作れる |
| 決7 | 1機能1ファイル | 同じファイルを触らず、変更の衝突を減らす |
| 決8 | Python 3.14.4、Flask、peewee、SQLite、素のJavaScript | 第10〜11回の開発と同じで、班員が読める |
| 決9 | ゴールは作らない | 思い出の追加と共有が中心 |
| 決10 | 必須の機能は主に1人が作り、ほかの3人は小さい機能を1つずつとレビューを受け持つ | 作成者の選択。割り当ては [PLAN.md](PLAN.md) 3章 |
| 決11 | 1変更1プルリクエスト。全部を班員1人が承認する | 変更を追いやすくし、全員がコードを説明できるようにする |
| 決12 | 実装は Antigravity（Gemini）、最後のレビューは Claude Code。機能ごとの指示書は [tasks/](tasks/README.md) | 作成者の選択。作ったAIとは別のAIが確かめる |
| 決13 | A4 は momiji-jp、B5 は rrrrr6776、A7 は yuukikozakai3026-ctrl が作る | あみだくじで決めた。機能以外の担当は [PLAN.md](PLAN.md) 3.4 |

決3の補足：「予定」の枠も、入れ替えた枠として数える。元の設計書と同じ扱い。

### 3.2 班で確認すること

この設計書では「仮の答え」で書いている。違う場合は、実装を始める前に直す。

| 番号 | 確認すること | 仮の答え |
|---|---|---|
| 確1 | アプリ名 | MyMemoryRoom |
| 確3 | リポジトリの公開範囲。今は PUBLIC で、資料はプライベートを前提にしている | PRIVATE に変更する |
| 確4 | 生成AIの使い方のルール | 15.4 の案 |
| 確5 | リアクションの種類 | いいね、行ってみたい、勉強になった、私も行った |
| 確6 | コメントとリアクションの単位 | 枠ごと。写真上の好きな位置に貼る機能は作らない |
| 確7 | デモ動画の長さ。資料には「5分以内」と「3分」の両方がある | 3分で作り、教員に確認する |

---

## 4. 使う人の体験とデモ動画

### 4.1 初めて使うとき

1. トップページに「知の書斎」が1つ表示される。
2. 開くと、見本が飾られた書斎の正面が見える。アバターが「枠を押してみてね」と話しかける。
3. 右の壁へ移ると知識ボードがあり、「建築 知1 ⇄ 体1」と書かれている。
4. 「建築」を押すと、同じタグの枠だけが光り、他は暗くなる。正面への矢印に「2」と出る。
5. 正面へ戻ると、本（知識）と額縁（体験）が光っている。ここで仕組みが伝わる。

### 4.2 自分の部屋にするとき

1. 光を消し、額縁を押すと見本の内容が開く。「自分の思い出に入れ替える」を押す。
2. 写真を選び、タイトル、体験メモ、タグを入れて保存する。
3. 額縁の写真が変わり、進み具合が「1/6」になる。
4. 授業で知ったことを別の枠に書き、同じタグを付けて保存する。
5. **「『建築』で知識と体験がつながりました」と表示され、2つの枠が光る。**

### 4.3 振り返るとき

1. 「振り返り」ページでタグを選ぶ。
2. 左に知識、右に体験が並ぶ。全部の部屋から集めて表示する。
3. 気になる物を押すと、その枠がある部屋の壁へ移動する。

### 4.4 友達とやり取りするとき

1. 自分の部屋を `.myroom` ファイルに書き出し、友達に渡す。
2. 友達は読み込んで見学し、写真ごとにコメントとリアクションを付ける。
3. 友達が `.myreply` ファイルを書き出して返す。
4. 自分が読み込むと、元の部屋の写真にコメントが付く。

### 4.5 デモ動画の構成案（3分）

| 時間 | 見せるもの | 話すこと |
|---|---|---|
| 0:00〜0:20 | スマホの写真とノート | 「写真と学びは別々に忘れてしまう」 |
| 0:20〜0:50 | 書斎を見回し、「建築」を光らせる | 部屋の仕組みと、つながりの見え方 |
| 0:50〜1:40 | 自分の写真と知識を入れ、**つながった瞬間** | 主役の場面。ゆっくり見せる |
| 1:40〜2:05 | 振り返りページ | 左に知識、右に体験 |
| 2:05〜2:35 | 友達の部屋を見学し、コメントを返す | ファイルだけで共有できる |
| 2:35〜3:00 | カフェの部屋、画像の書き出し | 増やし続けられること |

---

## 5. 機能一覧

### 5.1 優先度の意味

| 優先度 | 意味 | 間に合わないとき |
|---|---|---|
| 必須 | 1.4 の完成の条件に必要 | 他を止めて全員で手伝う |
| 標準 | 使い心地と共有の楽しさを増やす | 下から順に外す |

A〜D は機能のまとまりの名前で、人の割り当てではない。作る順番と作る人は [PLAN.md](PLAN.md) 3章で決める。

### 5.2 共通（ベースで作る）

| ID | 機能 | 主なファイル |
|---|---|---|
| S1 | 起動とデータベース接続 | `app.py`、`settings.py`、`models/` |
| S2 | 見本書斎の自動作成 | `services/seed.py`、`services/room_factory.py` |
| S3 | 部屋データの取得 | `routes/rooms/get_room.py` |
| S4 | 3ページの骨組み | `routes/pages/`、`templates/` |
| S5 | 通信、エラー表示、編集禁止の判定 | `static/js/common/api.js`、`services/api_error.py`、`services/edit_guard.py` |

### 5.3 担当A：一覧・振り返り・反応

| ID | 機能 | 優先度 | 主なファイル |
|---|---|---|---|
| A1 | 部屋の一覧 | 必須 | `routes/rooms/list_rooms.py`、`static/js/dashboard/room_list.js` |
| A2 | 並び替えと絞り込み | 必須 | `static/js/dashboard/sort_filter.js` |
| A3 | 部屋の増築 | 必須 | `routes/rooms/create_room.py`、`static/js/dashboard/create_room.js` |
| A5 | 振り返り（知識と体験の並び） | 必須 | `routes/review/search_slots.py`、`static/js/review/result_list.js` |
| A6 | コメント | 標準 | `routes/comments/add_comment.py`、`static/js/room/comments.js` |
| A7 | リアクション | 標準 | `routes/reactions/toggle_reaction.py`、`static/js/room/reactions.js` |
| A4 | 部屋の削除 | 標準 | `routes/rooms/delete_room.py`、`static/js/dashboard/delete_room.js` |

### 5.4 担当B：部屋の見た目と移動

| ID | 機能 | 優先度 | 主なファイル |
|---|---|---|---|
| B1 | 壁の表示 | 必須 | `static/js/room/stage/draw_wall.js`、背景のSVG |
| B3 | 枠の表示 | 必須 | `static/js/room/stage/draw_slots.js` |
| B2 | 矢印での視点移動 | 必須 | `static/js/room/stage/wall_navigation.js` |
| B4 | ドアからの部屋移動 | 必須 | `static/js/room/door_menu.js` |
| B6 | アバター | 標準 | `static/js/room/stage/draw_avatar.js`、`static/js/room/avatar_panel.js` |
| B5 | 壁紙と時計 | 標準 | `routes/rooms/update_settings.py`、`static/js/room/settings_panel.js` |
| B7 | 地図のピン | 標準 | `routes/pins/add_pin.py`、`static/js/room/map_pins.js` |

### 5.5 担当C：思い出の編集とつながり

| ID | 機能 | 優先度 | 主なファイル |
|---|---|---|---|
| C1 | 枠の中身を見る | 必須 | `static/js/room/slot_viewer.js` |
| C2 | 枠の編集 | 必須 | `routes/slots/update_slot.py`、`static/js/room/slot_editor.js` |
| C3 | タグの整形 | 必須 | `services/tags.py` |
| C4 | つながりの計算 | 必須 | `services/link_finder.py`、`routes/links/list_links.py` |
| C5 | 知識ボード | 必須 | `static/js/room/stage/knowledge_board.js` |
| C6 | 同じタグを光らせる | 必須 | `static/js/room/highlight.js`、`static/js/room/link_panel.js` |
| C7 | つながった瞬間の知らせ | 必須 | `services/new_connections.py`、`static/js/room/connection_notice.js` |

### 5.6 担当D：画像とファイルの出し入れ

| ID | 機能 | 優先度 | 主なファイル |
|---|---|---|---|
| D1 | 画像の縮小とアップロード | 必須 | `routes/images/upload_image.py`、`static/js/common/shrink_image.js` |
| D2 | 部屋ファイルの書き出し | 必須 | `routes/files/export_room.py`、`services/myroom_writer.py` |
| D3 | 部屋ファイルの読み込み | 必須 | `routes/files/import_room.py`、`services/myroom_reader.py` |
| D4 | 見学専用の表示 | 必須 | `static/js/room/view_only.js` |
| D5 | PNG画像の書き出し | 必須 | `static/js/room/render_wall.js`、`static/js/room/export_png.js` |
| D6 | サムネイルの保存 | 標準 | `routes/files/save_thumbnail.py`、`static/js/room/save_thumbnail.js` |
| D7 | 感想ファイルの書き出し | 標準 | `routes/files/export_reply.py`、`services/reply_writer.py` |
| D8 | 感想ファイルの読み込み | 標準 | `routes/files/import_reply.py`、`services/reply_reader.py` |

---

## 6. 画面設計

画面は3つ。編集や設定は、ページを移動せずに重ねて表示する（HTML の `<dialog>` を使う）。

```mermaid
flowchart LR
    D["トップ<br>/"] -->|部屋を選ぶ| R["部屋<br>/rooms/ID"]
    D -->|振り返り| V["振り返り<br>/review"]
    V -->|結果を選ぶ| R
    R -->|戻る| D
    R -->|ドアで移動| R
    R -->|振り返り| V
```

### 6.1 トップページ `/`

```text
┌──────────────────────────────────────────────────────┐
│ MyMemoryRoom                            [振り返り]   │
├──────────────────────────────────────────────────────┤
│ [部屋を読み込む] [感想を読み込む]                    │
│ 並び替え [更新が新しい順 ▼]  表示 [すべて ▼]         │
│                                                      │
│ ┌────────────┐ ┌────────────┐ ┌ ─ ─ ─ ─ ─ ┐         │
│ │ サムネイル │ │ サムネイル │   ＋ 新しい部屋       │
│ │ 知の書斎   │ │ 友達の部屋 │ │ 書斎をあと2枠       │
│ │ 4/6        │ │ 見学専用   │   埋めると作れます    │
│ │ 12/24 15:30│ │ 12/24 16:00│ └ ─ ─ ─ ─ ─ ┘         │
│ └────────────┘ └────────────┘                        │
└──────────────────────────────────────────────────────┘
```

- 増築できないときは「＋ 新しい部屋」を押せない状態にし、残りの枠数を表示する。
- 部屋が1つもない状態は起きない。最初の書斎は削除できないため。

### 6.2 部屋ページ `/rooms/<id>`

```text
┌──────────────────────────────────────────────────────┐
│ ← 一覧  知の書斎  4/6        [見た目] [書き出す ▼]   │
├──────────────────────────────────────────────────────┤
│                                                      │
│   ┌──────┐                                           │
│   │ 額縁 │                                           │
│ ◀ └──────┘                                        ▶  │
│ 左      ┌──────┐   (吹き出し)        ┌───┐        右 │
│         │ PC   │    アバター         │ 本│           │
│         └──────┘                     └───┘           │
│                   ▼ ドア（部屋移動）                 │
├──────────────────────────────────────────────────────┤
│ つながりパネル：建築  知1 ⇄ 体1        [光を消す]    │
└──────────────────────────────────────────────────────┘
```

| 壁 | 役割 | 置く物 |
|---|---|---|
| 正面 | 部屋の主役 | 枠、アバター、下のドア |
| 左 | 時間と場所 | 時計、地図、枠 |
| 右 | 知識とのつながり | 知識ボード、枠、ドア |

- ステージ（部屋の絵の部分）は横16:縦10。最大幅は960px。
- 左の壁では ◀ を、右の壁では ▶ を出さない。1周はしない。
- キーボードの ← → でも視点を動かせる。文字の入力中は動かさない。
- 正面下の「▼ ドア」と右の壁のドアは、同じ部屋移動メニューを開く。
- URL で最初の状態を指定できる。例：`/rooms/3?wall=left&tag=建築&slot=14`。最初の `room:loaded` のときに1回だけ、`wall` は `wall_navigation.js`、`tag` は `highlight.js`、`slot` は `slot_viewer.js` が読む。知らない値は無視する。

### 6.3 枠を見る画面

```text
┌─────────────────────────────────────────┐
│ 本棚の推し本                        [×] │
│ ┌────────────┐  レンガの積み方の本      │
│ │   写真     │  [体験済み] 2026-12-20   │
│ │            │  タグ： (建築) (本)      │
│ └────────────┘                          │
│ 体験：（なし）                          │
│ 知識：イギリス積みは、長い面の段と…     │
│ 👍2  🚶1  💡0  🙌0                      │
│ ─ コメント ──────────────────────────── │
│ さくら：私もこの本を読んだ！            │
│ [名前      ] [コメント          ] [送る]│
│                          [入れ替える]   │
└─────────────────────────────────────────┘
```

- タグを押すと画面を閉じ、同じタグの枠を光らせる。
- 見学専用の部屋では「入れ替える」を出さない。コメントとリアクションは使える。
- 見本と空きの枠では、コメントとリアクションの欄を出さない。
- 空きの枠を押したときは、この画面を出さずに編集画面を開く。見学専用の部屋では編集画面も開かず、「空きの枠です。」と知らせる。

### 6.4 枠を編集する画面

| 項目 | 入力方法 | 必須 | 制限 |
|---|---|---|---|
| 写真 | ファイル選択と確認表示 | 任意 | 縮小後5MBまで |
| 状態 | 体験済み / 予定 | 必須 | 最初は「体験済み」 |
| タイトル | 1行 | 必須 | 40文字まで |
| 日付 | 日付選択 | 任意 | 予定では行く予定の日 |
| 体験メモ | 複数行 | 任意 | 500文字まで |
| 知識メモ | 複数行 | 任意 | 500文字まで |
| タグ | 「、」か「,」で区切る | 任意 | 5個まで、1個20文字まで |

- 見本の枠を編集するときは空の状態で開き、見本の文章は入力例として薄く出す。見本の文章や写真は保存されない。
- 写真がない枠は、タイトルを書いた紙のカードとして飾る。知識だけの枠を作りやすくするため。
- 体験メモの説明文は「行った・食べた・作ったこと」、知識メモは「授業・本・動画で知ったこと」とする。

### 6.5 振り返りページ `/review`

```text
┌──────────────────────────────────────────────────────┐
│ ← 一覧   振り返り                                    │
│ タグ： (★建築 3) (★コーヒー 2) (旅行 1)              │
│ 種類 [すべて ▼]  状態 [すべて ▼]  検索 [        ]    │
├──────────────────────────┬───────────────────────────┤
│ 知識                     │ 体験                      │
│ ┌──────────────────────┐ │ ┌───────────────────────┐ │
│ │ レンガの積み方の本   │ │ │ 古い洋館を見に行った  │ │
│ │ 知の書斎・正面       │ │ │ 知の書斎・正面        │ │
│ └──────────────────────┘ │ └───────────────────────┘ │
└──────────────────────────┴───────────────────────────┘
```

- ★は「つながった」タグ。
- 両方のメモがある枠は、左右の両方に出す。
- どちらの印もない枠（メモのない予定など）は、下の「その他」に出す。
- 見本、空き、見学専用の部屋は含めない。

---

## 7. 部屋の定義ファイル

部屋ごとに HTML を作らず、背景と枠の位置を JSON に書く。ジャンルを1つ増やすときは、JSON を1つと背景を3枚足すだけでよい。

### 7.1 位置の書き方

- `left`、`top`、`width`、`height` は、ステージの幅と高さに対する割合（%）。
- 枠、時計、地図、知識ボード、ドアは互いに重ねない。
- `slot_key` は1つの部屋の中で重ならない英語名にする。公開後に変えると、保存済みデータと合わなくなる。

### 7.2 書斎

`config/rooms/study.json`

```json
{
  "genre": "study",
  "name": "知の書斎",
  "description": "学びと体験を並べる最初の部屋",
  "default_wallpaper": "wood",
  "walls": {
    "front": {
      "background": "/static/assets/rooms/study_front.svg",
      "slots": [
        {"slot_key": "wall_frame_1", "label": "壁の額縁", "left": 18, "top": 14, "width": 16, "height": 18},
        {"slot_key": "pc_screen", "label": "デスクのPC画面", "left": 26, "top": 46, "width": 16, "height": 14},
        {"slot_key": "favorite_book", "label": "本棚の推し本", "left": 72, "top": 28, "width": 11, "height": 18}
      ]
    },
    "left": {
      "background": "/static/assets/rooms/study_left.svg",
      "clock": {"left": 6, "top": 10, "width": 12, "height": 19},
      "map": {"left": 22, "top": 18, "width": 44, "height": 54},
      "slots": [
        {"slot_key": "left_frame_1", "label": "棚の上の写真", "left": 72, "top": 18, "width": 16, "height": 18},
        {"slot_key": "left_frame_2", "label": "棚の下の写真", "left": 72, "top": 52, "width": 16, "height": 18}
      ]
    },
    "right": {
      "background": "/static/assets/rooms/study_right.svg",
      "board": {"left": 8, "top": 14, "width": 34, "height": 62},
      "door": {"left": 72, "top": 20, "width": 20, "height": 70},
      "slots": [
        {"slot_key": "memo_photo_1", "label": "メモボードの写真", "left": 48, "top": 28, "width": 16, "height": 18}
      ]
    }
  }
}
```

### 7.3 カフェ

`config/rooms/cafe.json`

```json
{
  "genre": "cafe",
  "name": "グルメ・カフェの部屋",
  "description": "行った店や、次に行きたい店を飾る部屋",
  "default_wallpaper": "pastel",
  "walls": {
    "front": {
      "background": "/static/assets/rooms/cafe_front.svg",
      "slots": [
        {"slot_key": "menu_board_1", "label": "黒板メニューの左", "left": 18, "top": 16, "width": 13, "height": 16},
        {"slot_key": "menu_board_2", "label": "黒板メニューの右", "left": 34, "top": 16, "width": 13, "height": 16},
        {"slot_key": "wall_frame_1", "label": "カフェの額縁", "left": 70, "top": 14, "width": 15, "height": 18},
        {"slot_key": "stand_board", "label": "立て看板", "left": 68, "top": 64, "width": 13, "height": 20}
      ]
    },
    "left": {
      "background": "/static/assets/rooms/cafe_left.svg",
      "clock": {"left": 6, "top": 10, "width": 12, "height": 19},
      "map": {"left": 22, "top": 18, "width": 44, "height": 54},
      "slots": [
        {"slot_key": "left_frame_1", "label": "お気に入りの写真", "left": 72, "top": 28, "width": 16, "height": 18}
      ]
    },
    "right": {
      "background": "/static/assets/rooms/cafe_right.svg",
      "board": {"left": 8, "top": 14, "width": 34, "height": 62},
      "door": {"left": 72, "top": 20, "width": 20, "height": 70},
      "slots": [
        {"slot_key": "memo_photo_1", "label": "次に行く店のメモ", "left": 48, "top": 28, "width": 16, "height": 18}
      ]
    }
  }
}
```

### 7.4 全部屋で共通の位置

アバターと矢印の位置はどの部屋でも同じ。`static/js/room/stage/stage_layout.js` に定数で書き、画面表示と PNG 書き出しの両方から使う。

`static/js/room/stage/stage_layout.js` に書く値

```json
{
  "arrow_left": {"left": 0, "top": 34, "width": 4, "height": 12},
  "arrow_right": {"left": 96, "top": 34, "width": 4, "height": 12},
  "arrow_door": {"left": 40, "top": 95, "width": 20, "height": 5},
  "avatar": {
    "left": {"left": 4, "top": 64, "width": 12, "height": 30},
    "center": {"left": 46, "top": 64, "width": 12, "height": 30},
    "right": {"left": 86, "top": 64, "width": 12, "height": 30}
  },
  "bubble": {
    "left": {"left": 3, "top": 48, "width": 15, "height": 15},
    "center": {"left": 45, "top": 48, "width": 15, "height": 15},
    "right": {"left": 84, "top": 48, "width": 15, "height": 15}
  }
}
```

### 7.5 選べる見た目

| ファイル | 内容 | 最初に用意する物 |
|---|---|---|
| `config/wallpapers.json` | `[{"id", "name", "image"}]` | `wood` 木目、`brick` レンガ、`pastel` パステル |
| `config/clocks.json` | 同じ形 | `classic` 丸時計、`modern` シンプル |
| `config/avatars.json` | 同じ形 | `default_1`、`default_2` |

### 7.6 絵を重ねる順番

下から順に描く。画面表示と PNG で同じ順番にする。

1. 壁紙（SVG を繰り返して敷く）
2. 部屋の背景（**壁の部分を透明にした** SVG。床、家具、ドアの絵を描く）
3. 時計、地図、知識ボード、ドアの透明なボタン（ドアの絵は背景にある）
4. 枠
5. アバターと吹き出し
6. 矢印（PNG には描かない）

背景の壁を塗ってしまうと、壁紙が隠れる。SVG には `width="1280" height="800"` を必ず書く。書かないと、ブラウザによっては PNG に描けないことがある。

### 7.7 最初の見本

`config/samples.json` に置く。開いてすぐ「つながった」タグと「まだつながっていないタグ」の両方を見せる。

| 枠 | タイトル | 体験メモ | 知識メモ | タグ |
|---|---|---|---|---|
| `wall_frame_1` | 古い洋館を見に行った | 壁のレンガが、段ごとに違う並び方をしていた | なし | 建築、旅行 |
| `favorite_book` | レンガの積み方の本 | なし | イギリス積みは、レンガの長い面だけの段と短い面だけの段を交互に積む | 建築、本 |
| `pc_screen` | 授業で作ったWebアプリ | 班で予約管理アプリを完成させた | なし | プログラミング |
| `left_frame_1` | 喫茶店のモーニング | 深煎りのコーヒーが苦くておいしかった | なし | コーヒー |
| `left_frame_2` | コーヒー豆の焙煎 | なし | 焙煎が深いほど苦味が、浅いほど酸味が目立ちやすい | コーヒー |
| `memo_photo_1` | 海の見える駅 | 電車を待つ間に海を眺めた | なし | 旅行 |

- つながっているタグ：建築、コーヒー
- つながっていないタグ：旅行（体験だけ）、本（知識だけ）、プログラミング（体験だけ）

---

## 8. データベース設計

### 8.1 全体

```mermaid
erDiagram
    room ||--|{ slot : "部屋は枠を持つ"
    room ||--o{ map_pin : "部屋はピンを持つ"
    slot ||--o{ map_pin : "ピンは枠を指せる"
    slot ||--o{ comment : "枠にコメントが付く"
    slot ||--o{ reaction : "枠に反応が付く"
```

- 画像の本体は `static/uploads/` に置き、データベースには場所だけを保存する。
- 日時は日本時間で保存する。
- 接続時に `pragmas={"foreign_keys": 1}` を指定する。指定しないと、部屋を消しても枠やコメントが残る。

### 8.2 `room`（部屋）

| 列 | peewee の型 | 必須・初期値 | 説明 |
|---|---|---|---|
| `id` | 自動 | | 番号 |
| `room_uid` | `CharField(32)` | 必須 | 部屋を見分ける ID。`uuid4().hex`。読み込んだ部屋は元の値を引き継ぐので、**重複を許す** |
| `title` | `CharField(30)` | 必須 | 部屋の名前 |
| `genre` | `CharField(20)` | 必須 | `study` など。定義ファイルの名前 |
| `wallpaper` | `CharField(20)` | 必須 | 壁紙の `id` |
| `clock_style` | `CharField(20)` | `classic` | 時計の `id` |
| `clock_label` | `CharField(10)` | 空文字 | 時計の下に出す言葉。例：夕方 |
| `avatar_image` | `CharField(200)` | 1つ目のアバター | 画像の場所 |
| `avatar_position` | `CharField(10)` | `center` | `left`、`center`、`right`、`none` |
| `avatar_comment` | `CharField(30)` | 空文字 | 吹き出し |
| `thumbnail_path` | `CharField(200)` | 空文字 | 空なら正面の背景を代わりに出す |
| `is_initial` | `BooleanField` | `False` | 最初の書斎だけ `True` |
| `is_imported` | `BooleanField` | `False` | 見学専用なら `True` |
| `created_at` | `DateTimeField` | 現在 | 作った日時 |
| `updated_at` | `DateTimeField` | 現在 | 更新日順の並び替えに使う |

`updated_at` を更新するのは、枠の編集、見た目の変更、ピンの追加と削除のとき。コメント、リアクション、サムネイルでは更新しない。

### 8.3 `slot`（枠）

| 列 | peewee の型 | 必須・初期値 | 説明 |
|---|---|---|---|
| `id` | 自動 | | 番号 |
| `room` | `ForeignKeyField(Room, backref="slots", on_delete="CASCADE")` | 必須 | どの部屋か |
| `slot_key` | `CharField(30)` | 必須 | 定義ファイルの名前と同じ |
| `status` | `CharField(10)` | `empty` | 2章の4種類 |
| `title` | `CharField(40)` | 空文字 | タイトル |
| `image_path` | `CharField(200)` | 空文字 | 写真の場所 |
| `happened_on` | `DateField` | `NULL` | 日付 |
| `memo` | `TextField` | 空文字 | 体験メモ |
| `knowledge_note` | `TextField` | 空文字 | 知識メモ |
| `tags` | `CharField(120)` | 空文字 | 整形済みのタグを `,` でつないだもの |
| `updated_at` | `DateTimeField` | 現在 | 更新日時 |

- `room` と `slot_key` の組は重複できない。
- 壁の向きと表示名は保存しない。定義ファイルから求める。同じ情報を2か所に持つと、ずれるため。

### 8.4 `comment`（コメント）

| 列 | peewee の型 | 必須・初期値 | 説明 |
|---|---|---|---|
| `id` | 自動 | | 番号 |
| `slot` | `ForeignKeyField(Slot, backref="comments", on_delete="CASCADE")` | 必須 | どの枠か |
| `comment_uid` | `CharField(32)` | 必須 | 感想ファイルを2回読み込んでも増えないようにする ID |
| `author_name` | `CharField(20)` | 必須 | 書いた人の名前 |
| `body` | `CharField(200)` | 必須 | 本文 |
| `slot_title` | `CharField(40)` | 必須 | コメントした時点の枠のタイトル |
| `created_at` | `DateTimeField` | 現在 | 書いた日時 |

- `slot` と `comment_uid` の組は重複できない。
- `comment_uid` だけで重複を禁止してはいけない。1台のPCで「見学用の部屋」と「元の部屋」の両方を持つと、感想を取り込めなくなる。
- `slot_title` が今のタイトルと違うときは「『古い洋館』へのコメント」と添える。写真を入れ替えた後に、別の写真への感想に見えるのを防ぐ。

### 8.5 `reaction`（リアクション）

| 列 | peewee の型 | 必須・初期値 | 説明 |
|---|---|---|---|
| `id` | 自動 | | 番号 |
| `slot` | `ForeignKeyField(Slot, backref="reactions", on_delete="CASCADE")` | 必須 | どの枠か |
| `author_name` | `CharField(20)` | 必須 | 付けた人の名前 |
| `kind` | `CharField(20)` | 必須 | 下の表の種類 |
| `created_at` | `DateTimeField` | 現在 | 付けた日時 |

`slot`、`author_name`、`kind` の組は重複できない。

| `kind` | 表示 | 言葉 |
|---|---|---|
| `like` | 👍 | いいね |
| `want_to_go` | 🚶 | 行ってみたい |
| `learned` | 💡 | 勉強になった |
| `been_there` | 🙌 | 私も行った |

### 8.6 `map_pin`（地図のピン）

| 列 | peewee の型 | 必須・初期値 | 説明 |
|---|---|---|---|
| `id` | 自動 | | 番号 |
| `room` | `ForeignKeyField(Room, backref="map_pins", on_delete="CASCADE")` | 必須 | どの部屋か |
| `slot` | `ForeignKeyField(Slot, null=True, on_delete="SET NULL")` | `NULL` | 関係する枠 |
| `place_name` | `CharField(20)` | 必須 | 場所の名前 |
| `x_percent` | `FloatField` | 必須 | 地図の中の横位置。0〜100 |
| `y_percent` | `FloatField` | 必須 | 地図の中の縦位置。0〜100 |
| `created_at` | `DateTimeField` | 現在 | 追加した日時 |

### 8.7 クラスの役割

モデルには「自分のデータだけで答えられること」を書く。複数のデータを組み合わせる処理は `services/` に書く。

| クラス | メソッド | 返すもの |
|---|---|---|
| `Room` | `filled_count()` | 埋まった枠の数 |
| `Room` | `is_filled()` | 全部の枠が埋まっていれば `True` |
| `Room` | `touch()` | なし。`updated_at` を今にして保存する |
| `Room` | `update_settings(values)` | なし。確認済みの見た目を保存し、`updated_at` も更新する |
| `Room` | `to_dict()` | API で返す辞書 |
| `Slot` | `is_filled()` | 状態が `planned` か `done` なら `True` |
| `Slot` | `has_knowledge()` | 「知」の印が付くか |
| `Slot` | `has_experience()` | 「体」の印が付くか |
| `Slot` | `can_receive_feedback()` | コメントとリアクションを付けられるか。`is_filled()` と同じ条件 |
| `Slot` | `tag_list()` | タグのリスト |
| `Slot` | `to_dict()` | API で返す辞書 |
| `MapPin`、`Comment` | `to_dict()` | API で返す辞書 |
| `RoomTemplate` | `slot_keys()`、`find_slot(slot_key)` | 定義ファイルの内容。`services/room_template.py` |
| `TagLink` | `is_connected()`、`to_dict()` | 9章のつながり。`services/link_finder.py` |

### 8.8 増築できる条件

「最初の書斎（`is_initial`）の6枠が、すべて `planned` か `done`」のとき増築できる。2部屋目以降が埋まっているかは見ない。

### 8.9 表の形を変えたいとき

第10〜11回と同じ `create_tables(safe=True)` を使う。新しい表は自動で追加されるが、**既存の表に列を足しても反映されない**。列を変えたときは次のようにする。

1. 変更を班の連絡先で知らせ、プルリクエストの説明にも書く。
2. 各自が `instance/my_memory_room.db` の名前を変えて残し、起動し直す。

---

## 9. つながりの計算

主役の機能なので、考え方を先に決めておく。

### 9.1 タグの整え方（C3）

保存する前にサーバーで整える。以後の比較は、単純な一致だけで済む。

1. `unicodedata.normalize("NFKC", text)` で全角と半角をそろえる。
2. 「,」と「、」で分ける。全角の「，」は、1 で「,」になっている。
3. 前後の空白と、先頭の `#` を取る。
4. 英字を小文字にする。
5. 空のものと重複を除く。順番は入力した順を保つ。
6. 5個を超える、または20文字を超えるタグがあればエラーにする。勝手に切らない。

| 入力 | 結果 |
|---|---|
| `建築、 #旅行` | `["建築", "旅行"]` |
| `Ｐｙｔｈｏｎ,python` | `["python"]` |
| `、、` | `[]` |

「Python」と入力しても「python」と表示される。表記ゆれでつながらないことを防ぐほうを優先した。

### 9.2 対象になる枠

| 開いている部屋 | 対象の枠 |
|---|---|
| 自分の部屋 | 自分の**全部の部屋**の枠。見本も含む |
| 見学専用の部屋 | **その部屋だけ**の枠 |

友達の記録と自分の記録は混ぜない。見本を含めるのは、起動直後から仕組みを見せるため。

### 9.3 「つながった」の判定

```python
def is_connected(self) -> bool:
    """知識の枠と体験の枠が、別々に1つ以上あれば True を返す。"""
    knowledge = [slot for slot in self.slots if slot.has_knowledge()]
    experience = [slot for slot in self.slots if slot.has_experience()]
    return any(k.id != e.id for k in knowledge for e in experience)
```

| 同じタグの枠 | 判定 | 理由 |
|---|---|---|
| 知1つ、体1つ | つながった | 基本の形 |
| 体2つ | まだ | 知識がない |
| 知と体の両方を持つ枠が1つだけ | まだ | 別の枠ではない |
| 両方を持つ枠が1つ、体が1つ | つながった | 別の枠の組がある |
| 知識メモのある予定が1つ、体が1つ | つながった | 「調べてから行く」も含める |

### 9.4 つながった瞬間（C7）

枠を保存するとき、保存前と保存後で「つながったタグ」を比べる。後にだけあるタグが、今回つながったタグになる。

1. 保存前の、つながったタグの集まりを求める。
2. 枠を保存する。
3. 保存後の、つながったタグの集まりを求める。
4. 差を `new_connections` として返す。

すでにつながっているタグに3つ目を足しても、知らせは出ない。

**この計算では見本の枠を数えない。** 見本どうしは最初からつながっているので、数えると、自分の思い出が初めてつながったときに知らせが出なくなる。知識ボードと光る表示では、9.2 のとおり見本も含める。

---

## 10. Web API

### 10.1 共通の決まり

- 送る本文と返す本文は JSON。ファイルを送る API だけ `multipart/form-data` を使う。
- 日付は `YYYY-MM-DD`、日時は `YYYY-MM-DDTHH:MM:SS` の文字列。
- 失敗したときは、次の形で返す。`field` は、入力欄に関係するエラーのときだけ付ける。

```json
{"error": "タイトルを入力してください。", "field": "title"}
```

| 番号 | 使う場面 |
|---|---|
| 200 | 成功 |
| 201 | 新しく作った |
| 400 | 入力が正しくない |
| 403 | してはいけない操作（見学専用の部屋の編集など） |
| 404 | 対象がない |
| 413 | ファイルが大きすぎる |
| 501 | まだ作っていない（ベースの空ファイルが返す） |

### 10.2 一覧

| 機能 | メソッド | URL | ファイル |
|---|---|---|---|
| S4 | GET | `/` | `routes/pages/dashboard_page.py` |
| S4 | GET | `/rooms/<room_id>` | `routes/pages/room_page.py` |
| S4 | GET | `/review` | `routes/pages/review_page.py` |
| S3 | GET | `/api/rooms/<room_id>` | `routes/rooms/get_room.py` |
| A1、A2 | GET | `/api/rooms` | `routes/rooms/list_rooms.py` |
| A3 | GET | `/api/genres` | `routes/rooms/list_genres.py` |
| A3 | POST | `/api/rooms` | `routes/rooms/create_room.py` |
| A4 | DELETE | `/api/rooms/<room_id>` | `routes/rooms/delete_room.py` |
| A5 | GET | `/api/review` | `routes/review/search_slots.py` |
| A6 | GET | `/api/slots/<slot_id>/comments` | `routes/comments/list_comments.py` |
| A6 | POST | `/api/slots/<slot_id>/comments` | `routes/comments/add_comment.py` |
| A6 | DELETE | `/api/comments/<comment_id>` | `routes/comments/delete_comment.py` |
| A7 | GET | `/api/slots/<slot_id>/reactions` | `routes/reactions/list_reactions.py` |
| A7 | POST | `/api/slots/<slot_id>/reactions` | `routes/reactions/toggle_reaction.py` |
| B5、B6 | GET | `/api/options` | `routes/rooms/list_options.py` |
| B5、B6 | PATCH | `/api/rooms/<room_id>/settings` | `routes/rooms/update_settings.py` |
| B7 | POST | `/api/rooms/<room_id>/pins` | `routes/pins/add_pin.py` |
| B7 | DELETE | `/api/pins/<pin_id>` | `routes/pins/delete_pin.py` |
| C2 | PUT | `/api/slots/<slot_id>` | `routes/slots/update_slot.py` |
| C4 | GET | `/api/rooms/<room_id>/links` | `routes/links/list_links.py` |
| D1 | POST | `/api/images` | `routes/images/upload_image.py` |
| D2 | GET | `/api/rooms/<room_id>/export` | `routes/files/export_room.py` |
| D3 | POST | `/api/rooms/import` | `routes/files/import_room.py` |
| D6 | POST | `/api/rooms/<room_id>/thumbnail` | `routes/files/save_thumbnail.py` |
| D7 | GET | `/api/rooms/<room_id>/reply` | `routes/files/export_reply.py` |
| D8 | POST | `/api/replies/import` | `routes/files/import_reply.py` |

`<room_id>` などの番号は、Flask の `<int:room_id>` で受け取る。

### 10.3 部屋データの取得（S3）

`GET /api/rooms/1`。部屋ページで最初に1回呼び、内容が変わったら呼び直す。

```json
{
  "room": {
    "id": 1,
    "title": "知の書斎",
    "genre": "study",
    "genre_name": "知の書斎",
    "wallpaper": "wood",
    "wallpaper_image": "/static/assets/wallpapers/wood.svg",
    "clock_style": "classic",
    "clock_image": "/static/assets/clocks/classic.svg",
    "clock_label": "夕方",
    "avatar_image": "/static/assets/avatars/default_1.svg",
    "avatar_position": "center",
    "avatar_comment": "枠を押してみてね",
    "thumbnail": "/static/assets/rooms/study_front.svg",
    "is_initial": true,
    "is_imported": false,
    "filled_count": 1,
    "slot_count": 6,
    "updated_at": "2026-12-24T15:30:00"
  },
  "walls": {"front": {}, "left": {}, "right": {}},
  "slots": [
    {
      "id": 3,
      "room_id": 1,
      "slot_key": "favorite_book",
      "label": "本棚の推し本",
      "wall": "front",
      "status": "done",
      "title": "レンガの積み方の本",
      "image_path": "",
      "happened_on": "2026-12-20",
      "memo": "",
      "knowledge_note": "イギリス積みは…",
      "tags": ["建築", "本"],
      "has_knowledge": true,
      "has_experience": false,
      "comment_count": 1,
      "reaction_counts": {"like": 2, "want_to_go": 1, "learned": 0, "been_there": 0}
    }
  ],
  "map_pins": [
    {"id": 1, "slot_id": 3, "place_name": "駅前", "x_percent": 65.2, "y_percent": 58.1}
  ],
  "reaction_kinds": [
    {"kind": "like", "emoji": "👍", "label": "いいね"}
  ],
  "can_create_room": false
}
```

- `walls` には、7章の定義ファイルの `walls` をそのまま入れる。
- `thumbnail` は、`thumbnail_path` が空なら正面の背景の場所にする。

### 10.4 担当Aの API

**`GET /api/rooms?sort=updated_desc&filter=all`**

| 引数 | 選べる値 | 省略時 |
|---|---|---|
| `sort` | `updated_desc`、`created_desc`、`title_asc` | `updated_desc` |
| `filter` | `all`、`mine`、`imported` | `all` |

返す内容は `{"rooms": [10.3 の room と同じ形], "can_create_room": false, "remaining_slots": 2}`。`remaining_slots` は、最初の書斎であと何枠埋めればよいか。選べない値は 400。

**`GET /api/genres`**：`{"genres": [{"genre": "cafe", "name": "...", "description": "...", "thumbnail": "..."}]}`

**`POST /api/rooms`**：`{"title": "行きつけのカフェ", "genre": "cafe"}` を送る。201 で `{"room": {...}}`。

| 失敗 | 番号 | 文章 |
|---|---|---|
| 書斎がまだ埋まっていない | 403 | 最初の書斎をあと2枠埋めると作れます。 |
| 名前が空、または30文字を超える | 400 | 部屋の名前は1〜30文字で入力してください。 |
| ないジャンル | 400 | 部屋の種類を選んでください。 |

**`DELETE /api/rooms/<room_id>`**：200 で `{"deleted_id": 5}`。最初の書斎は 403「最初の書斎は削除できません。」

**`GET /api/review?tag=建築&kind=all&status=all&q=`**

| 引数 | 選べる値 |
|---|---|
| `tag` | 整形後のタグ。空なら指定なし |
| `kind` | `all`、`knowledge`、`experience`、`connected`（つながったタグを持つ枠） |
| `status` | `all`、`planned`、`done` |
| `q` | タイトルと2つのメモに含まれる言葉 |

返す内容は `{"slots": [...], "tags": [{"tag": "建築", "count": 3, "is_connected": true}]}`。`slots` は 10.3 の枠に `room_title` を足した形。日付の新しい順で、日付のないものは最後。

`tags` は、絞り込みに関係なく、対象になる全部の枠から作る。見本は含めないので、部屋ページのつながりとは結果が違うことがある。

**コメント**

- `GET`：`{"comments": [{"id", "author_name", "body", "slot_title", "is_for_previous_title", "created_at"}]}`。古い順。
- `POST`：`{"author_name": "さくら", "body": "私も読んだ！"}` を送る。201 で `{"comment": {...}}`。
- `DELETE`：200 で `{"deleted_id": 8}`。
- 見本と空きの枠への `POST` は 400「思い出が入った枠にだけ付けられます。」

**リアクション**

- `GET`：`{"reactions": [{"kind", "emoji", "label", "count", "names": ["さくら"]}]}`。4種類を必ず全部返す。
- `POST`：`{"author_name": "さくら", "kind": "like"}` を送る。まだなら付け、付いていれば外す。返す内容は `GET` と同じ。

### 10.5 担当Bの API

**`GET /api/options`**：`{"wallpapers": [...], "clocks": [...], "avatars": [...]}`。7.5 のファイルの中身。

**`PATCH /api/rooms/<room_id>/settings`**：変えたい項目だけ送る。200 で `{"room": {...}}`。

| 項目 | 確認すること |
|---|---|
| `title` | 1〜30文字 |
| `wallpaper`、`clock_style` | 一覧にある `id` |
| `clock_label` | 10文字まで |
| `avatar_image` | 用意したアバターか、アップロード済みの画像 |
| `avatar_position` | `left`、`center`、`right`、`none` |
| `avatar_comment` | 30文字まで |

知らない項目が入っていたら 400 にする。書き間違いに早く気づくため。

**`POST /api/rooms/<room_id>/pins`**：`{"place_name": "駅前", "x_percent": 65.2, "y_percent": 58.1, "slot_id": null}`。201 で `{"map_pin": {...}}`。`slot_id` は同じ部屋の枠だけ。

**`DELETE /api/pins/<pin_id>`**：200 で `{"deleted_id": 2}`。

### 10.6 担当Cの API

**`PUT /api/slots/<slot_id>`**：全部の項目を毎回送る。送った内容で置き換える。

```json
{
  "status": "done",
  "title": "古い洋館を見に行った",
  "image_path": "/static/uploads/0123456789abcdef0123456789abcdef.jpg",
  "happened_on": "2026-12-20",
  "memo": "段ごとに並び方が違った",
  "knowledge_note": "",
  "tags": "建築、旅行"
}
```

返す内容：

```json
{
  "slot": {},
  "filled_count": 2,
  "slot_count": 6,
  "can_create_room": false,
  "new_connections": ["建築"]
}
```

| 失敗 | 番号 | `field` |
|---|---|---|
| 項目が足りない、または知らない項目がある | 400 | その項目 |
| `status` が `planned`、`done` 以外 | 400 | `status` |
| タイトルが空、または40文字を超える | 400 | `title` |
| メモが500文字を超える | 400 | `memo` か `knowledge_note` |
| 日付の形が違う | 400 | `happened_on` |
| タグが多すぎる、長すぎる | 400 | `tags` |
| 画像の場所が正しくない、または存在しない | 400 | `image_path` |
| 見学専用の部屋の枠 | 403 | なし |

`image_path` は、空文字か、`/static/uploads/` の中に実際にあるファイルだけを認める。

**`GET /api/rooms/<room_id>/links`**：開いている部屋にあるタグごとに返す。

```json
{
  "links": [
    {
      "tag": "建築",
      "is_connected": true,
      "slots": [
        {"slot_id": 1, "room_id": 1, "room_title": "知の書斎", "wall": "front",
         "label": "壁の額縁", "title": "古い洋館を見に行った",
         "has_knowledge": false, "has_experience": true, "status": "sample"}
      ]
    }
  ]
}
```

並び順は、つながったタグが先。次に枠の数が多い順、最後にタグの文字順。

### 10.7 担当Dの API

| API | 送る物 | 返す物 |
|---|---|---|
| `POST /api/images` | `image`（ファイル） | 201 `{"image_path": "/static/uploads/....jpg"}` |
| `GET /api/rooms/<room_id>/export` | なし | `.myroom` ファイル |
| `POST /api/rooms/import` | `file`（`.myroom`） | 201 `{"room": {...}}` |
| `POST /api/rooms/<room_id>/thumbnail` | `image`（PNG） | 200 `{"thumbnail": "..."}` |
| `GET /api/rooms/<room_id>/reply` | なし | `.myreply` ファイル |
| `POST /api/replies/import` | `file`（`.myreply`） | 200 `{"room_id": 1, "added_comments": 2, "added_reactions": 3, "skipped": 0}` |

| 失敗 | 番号 | 文章 |
|---|---|---|
| 画像でない、対応していない形 | 400 | JPEG・PNG・WebP の画像を選んでください。 |
| 画像が5MBを超える | 413 | 画像は5MBまでです。 |
| 見学専用の部屋を書き出そうとした | 403 | 友達の部屋は書き出せません。 |
| 部屋ファイルとして読めない | 400 | 部屋ファイルとして読み込めません。 |
| 新しい版のファイル | 400 | このアプリより新しい形式のファイルです。 |
| 自分の部屋の感想ファイルを書き出そうとした | 400 | 感想ファイルは、友達の部屋で書き出します。 |
| 感想が1つもない | 400 | まだコメントもリアクションもありません。 |
| 感想の宛先の部屋がない | 404 | この感想の宛先になる部屋が見つかりません。 |

---

## 11. 受け渡しファイルの形式

画像ファイル（`.png`）とデータファイル（`.myroom`、`.myreply`）は拡張子で区別する。データファイルの中身はどちらも JSON（UTF-8）。

### 11.1 部屋ファイル `.myroom`

```json
{
  "format": "mymemoryroom-room",
  "version": 1,
  "exported_at": "2026-12-24T15:30:00",
  "room": {
    "room_uid": "0123456789abcdef0123456789abcdef",
    "title": "知の書斎",
    "genre": "study",
    "wallpaper": "wood",
    "clock_style": "classic",
    "clock_label": "夕方",
    "avatar_image": {"type": "asset", "path": "/static/assets/avatars/default_1.svg"},
    "avatar_position": "center",
    "avatar_comment": "ようこそ"
  },
  "slots": [
    {
      "slot_key": "wall_frame_1",
      "status": "done",
      "title": "古い洋館を見に行った",
      "image": {"type": "embedded", "mime": "image/jpeg", "data": "Base64の文字列"},
      "happened_on": "2026-12-20",
      "memo": "段ごとに並び方が違った",
      "knowledge_note": "",
      "tags": ["建築", "旅行"]
    }
  ],
  "map_pins": [
    {"place_name": "駅前", "x_percent": 65.2, "y_percent": 58.1, "slot_key": "wall_frame_1"}
  ]
}
```

画像の書き方は3通り。

| 画像 | 書き方 |
|---|---|
| アプリに最初から入っている画像 | `{"type": "asset", "path": "/static/assets/..."}` |
| 利用者がアップロードした画像 | `{"type": "embedded", "mime": "...", "data": "..."}` |
| なし | `null` |

アプリの画像は SVG なので、中身を入れずに場所だけを書く。読み込む側で、SVG のアップロードを許可しなくて済む。

**入れないもの**：データベースの番号、サムネイル、コメント、リアクション。コメントを書いた人の名前が、本人の知らないうちに第三者へ渡るのを防ぐ。

### 11.2 感想ファイル `.myreply`

```json
{
  "format": "mymemoryroom-reply",
  "version": 1,
  "exported_at": "2026-12-24T16:00:00",
  "room_uid": "0123456789abcdef0123456789abcdef",
  "comments": [
    {
      "comment_uid": "fedcba9876543210fedcba9876543210",
      "slot_key": "wall_frame_1",
      "slot_title": "古い洋館を見に行った",
      "author_name": "さくら",
      "body": "ここ行ってみたい！",
      "created_at": "2026-12-24T15:55:00"
    }
  ],
  "reactions": [
    {"slot_key": "wall_frame_1", "author_name": "さくら", "kind": "want_to_go", "created_at": "2026-12-24T15:55:00"}
  ]
}
```

### 11.3 感想が届くまで

```mermaid
sequenceDiagram
    participant A as 自分
    participant B as 友達
    A->>B: 部屋ファイルを渡す
    B->>B: 読み込んで見学し、コメントとリアクションを付ける
    B->>A: 感想ファイルを返す
    A->>A: room_uid が同じ自分の部屋を探し、枠ごとに追加する
```

- 同じ感想ファイルを2回読み込んでも増えない。コメントは `comment_uid`、リアクションは名前と種類で見分ける。
- 取り込んだ後に消したコメントは、同じファイルをもう一度読み込むと戻る。
- 見本に戻った枠はないので、`slot_key` が合えば必ず付けられる。

### 11.4 読み込みの手順

途中で失敗しても、中途半端な部屋を残さない。

1. 拡張子、JSON として読めるか、`format`、`version` を確認する。
2. 全部の項目を確認する。枠の確認には `services/slot_form.py`、画像の確認には `services/image_check.py` を使う。
3. 定義ファイルにないジャンル、壁紙、枠があればエラーにする。同じ `slot_key` が2回出てもエラーにする。
4. ここまで全部通ったら、画像を新しい名前で保存する。
5. `db.atomic()` の中で部屋、枠、ピンをまとめて作る。ファイルにない枠は `empty` で作る。

`.myroom` の枠は、`slot_form.py` の確認に加えて `sample` と `empty` も認める。

---

## 12. ファイル構成

### 12.1 1機能1ファイルの決まり

1. **1つのファイルは1つの機能だけに属する。** ファイルの先頭に機能の ID を書く。
2. `routes/` は受け取りと返事だけを書く。1ファイルに API は1つ。
3. `services/` は計算と確認を書く。Flask の `request` は使わない。単体でテストできるようにするため。
4. `models/` は表の形と、自分のデータだけで答えられることを書く。
5. 他の機能のファイルを直したいときは、担当者に相談してから直す。
6. 共通ファイルを直すときは、それだけのプルリクエストにする。

例外：`models/`、`app.py`、`main.js`、3つのページの HTML は、全部の機能から使う共通ファイル。ベースで作り終え、以後はなるべく変えない。

### 12.2 全ファイル

`[ ]` の中は機能の ID。各フォルダの空の `__init__.py` は省略している。

```text
Final-G18/
├── app.py                              [S1]
├── settings.py                         [S1]
├── requirements.txt                    [S1]
├── README.md                           [S1]
├── .gitignore                          [S1]
├── .python-version                     [S1]
├── requirements-dev.txt                [土台] 開発とCIだけで使う道具
├── .github/
│   ├── pull_request_template.md        [土台]
│   └── workflows/
│       ├── ci.yml                      [土台] 構文とテストの自動点検
│       └── ai-review.yml               [土台] Gemini によるレビュー
├── scripts/
│   └── ai_review.py                    [土台] Gemini にレビューを頼む
├── docs/
│   ├── DESIGN.md
│   ├── PLAN.md
│   ├── gui/                            場面別の画面イメージ
│   └── tasks/                          機能ごとの実装の指示書
├── config/
│   ├── rooms/study.json                [S2]
│   ├── rooms/cafe.json                 [S2]
│   ├── wallpapers.json                 [S2]
│   ├── clocks.json                     [S2]
│   ├── avatars.json                    [S2]
│   └── samples.json                    [S2]
├── models/
│   ├── __init__.py                     [S1] モデルの一覧と表の作成
│   ├── db.py                           [S1]
│   ├── room.py                         [S1]
│   ├── slot.py                         [S1]
│   ├── comment.py                      [S1]
│   ├── reaction.py                     [S1]
│   └── map_pin.py                      [S1]
├── services/
│   ├── api_error.py                    [S5]
│   ├── edit_guard.py                   [S5]
│   ├── find_or_404.py                  [S5]
│   ├── current_time.py                 [S1]
│   ├── room_template.py                [S2]
│   ├── options.py                      [S2]
│   ├── room_factory.py                 [S2]
│   ├── seed.py                         [S2]
│   ├── room_detail.py                  [S3]
│   ├── reaction_kinds.py               [S3] A7 でも使う
│   ├── review_search.py                [A5]
│   ├── comment_form.py                 [A6]
│   ├── reaction_summary.py             [A7]
│   ├── settings_form.py                [B5]
│   ├── pin_form.py                     [B7]
│   ├── slot_form.py                    [C2]
│   ├── tags.py                         [C3]
│   ├── link_finder.py                  [C4]
│   ├── new_connections.py              [C7]
│   ├── image_check.py                  [D1]
│   ├── image_store.py                  [D1]
│   ├── image_reference.py              [D2]
│   ├── myroom_writer.py                [D2]
│   ├── myroom_reader.py                [D3]
│   ├── reply_writer.py                 [D7]
│   └── reply_reader.py                 [D8]
├── routes/
│   ├── __init__.py                     [S1] Blueprint の登録
│   ├── pages/dashboard_page.py         [S4]
│   ├── pages/room_page.py              [S4]
│   ├── pages/review_page.py            [S4]
│   ├── rooms/get_room.py               [S3]
│   ├── rooms/list_rooms.py             [A1]
│   ├── rooms/list_genres.py            [A3]
│   ├── rooms/create_room.py            [A3]
│   ├── rooms/delete_room.py            [A4]
│   ├── rooms/list_options.py           [B5]
│   ├── rooms/update_settings.py        [B5]
│   ├── review/search_slots.py          [A5]
│   ├── comments/list_comments.py       [A6]
│   ├── comments/add_comment.py         [A6]
│   ├── comments/delete_comment.py      [A6]
│   ├── reactions/list_reactions.py     [A7]
│   ├── reactions/toggle_reaction.py    [A7]
│   ├── pins/add_pin.py                 [B7]
│   ├── pins/delete_pin.py              [B7]
│   ├── slots/update_slot.py            [C2]
│   ├── links/list_links.py             [C4]
│   ├── images/upload_image.py          [D1]
│   ├── files/export_room.py            [D2]
│   ├── files/import_room.py            [D3]
│   ├── files/save_thumbnail.py         [D6]
│   ├── files/export_reply.py           [D7]
│   └── files/import_reply.py           [D8]
├── templates/
│   ├── base.html                       [S4]
│   ├── dashboard.html                  [S4]
│   ├── room.html                       [S4]
│   ├── review.html                     [S4]
│   ├── dashboard/_create_room.html     [A3]
│   ├── dashboard/_import_room.html     [D3]
│   ├── dashboard/_import_reply.html    [D8]
│   ├── room/_comments.html             [A6]
│   ├── room/_reactions.html            [A7]
│   ├── room/_door_menu.html            [B4]
│   ├── room/_settings_panel.html       [B5]
│   ├── room/_avatar_panel.html         [B6]
│   ├── room/_slot_viewer.html          [C1]
│   ├── room/_slot_editor.html          [C2]
│   ├── room/_link_panel.html           [C6]
│   └── room/_export_menu.html          [D2]
├── static/
│   ├── css/common.css                  [S4]
│   ├── css/dashboard/room_list.css     [A1]
│   ├── css/dashboard/create_room.css   [A3]
│   ├── css/review/review.css           [A5]
│   ├── css/room/comments.css           [A6]
│   ├── css/room/reactions.css          [A7]
│   ├── css/room/stage.css              [B1]
│   ├── css/room/slots.css              [B3]
│   ├── css/room/door_menu.css          [B4]
│   ├── css/room/settings_panel.css     [B5]
│   ├── css/room/map_pins.css           [B7]
│   ├── css/room/slot_viewer.css        [C1]
│   ├── css/room/slot_editor.css        [C2]
│   ├── css/room/links.css              [C6]
│   ├── css/room/view_only.css          [D4]
│   ├── js/common/api.js                [S5]
│   ├── js/common/message.js            [S5]
│   ├── js/common/author_name.js        [A6]
│   ├── js/common/shrink_image.js       [D1]
│   ├── js/common/upload_image.js       [D1]
│   ├── js/dashboard/main.js            [S4]
│   ├── js/dashboard/room_list.js       [A1]
│   ├── js/dashboard/sort_filter.js     [A2]
│   ├── js/dashboard/create_room.js     [A3]
│   ├── js/dashboard/delete_room.js     [A4]
│   ├── js/dashboard/import_room.js     [D3]
│   ├── js/dashboard/import_reply.js    [D8]
│   ├── js/review/main.js               [S4]
│   ├── js/review/search_form.js        [A5]
│   ├── js/review/result_list.js        [A5]
│   ├── js/room/main.js                 [S4]
│   ├── js/room/room_state.js           [S4]
│   ├── js/room/comments.js             [A6]
│   ├── js/room/reactions.js            [A7]
│   ├── js/room/door_menu.js            [B4]
│   ├── js/room/settings_panel.js       [B5]
│   ├── js/room/avatar_panel.js         [B6]
│   ├── js/room/map_pins.js             [B7]
│   ├── js/room/slot_viewer.js          [C1]
│   ├── js/room/slot_editor.js          [C2]
│   ├── js/room/highlight.js            [C6]
│   ├── js/room/link_panel.js           [C6]
│   ├── js/room/connection_notice.js    [C7]
│   ├── js/room/export_room.js          [D2]
│   ├── js/room/view_only.js            [D4]
│   ├── js/room/render_wall.js          [D5]
│   ├── js/room/export_png.js           [D5]
│   ├── js/room/save_thumbnail.js       [D6]
│   ├── js/room/export_reply.js         [D7]
│   ├── js/room/stage/stage_layout.js   [S4]
│   ├── js/room/stage/draw_wall.js      [B1]
│   ├── js/room/stage/wall_navigation.js [B2]
│   ├── js/room/stage/draw_slots.js     [B3]
│   ├── js/room/stage/draw_clock.js     [B5]
│   ├── js/room/stage/draw_avatar.js    [B6]
│   ├── js/room/stage/knowledge_board.js [C5]
│   ├── js/room/stage/reaction_badge.js [A7]
│   ├── assets/rooms/                   [B1]
│   ├── assets/wallpapers/              [B5]
│   ├── assets/clocks/                  [B5]
│   ├── assets/avatars/                 [B6]
│   ├── assets/maps/                    [B7]
│   ├── assets/samples/                 [S2]
│   └── uploads/.gitkeep                [D1]
├── tests/                              （17章）
└── instance/                           （データベース。Git に入れない）
```

### 12.3 ファイルの先頭に書くこと

生成AIが作った所と、人間が確かめた所を区別するため、全部のコードファイルの先頭に書く。

```python
"""枠の編集を受け付ける API。

機能: C2 枠の編集
生成AI: あり（枠組みのみ） / なし / 全部
人間の確認: 未
"""
```

確認が済んだら「人間の確認: 済（日付、GitHubのID）」に変える。

### 12.4 API のファイルの形

1ファイルに Blueprint を1つ作る。名前は `ファイル名_bp` とする。

```python
from flask import Blueprint, jsonify, request

from models import Room
from services.edit_guard import require_editable
from services.find_or_404 import find_or_404
from services.settings_form import validate_settings

update_settings_bp = Blueprint("update_settings", __name__)


@update_settings_bp.route("/api/rooms/<int:room_id>/settings", methods=["PATCH"])
def update_settings(room_id):
    room = find_or_404(Room, room_id, "部屋が見つかりません。")
    require_editable(room)
    values = validate_settings(request.get_json())
    room.update_settings(values)
    return jsonify({"room": room.to_dict()})
```

`routes/__init__.py` には、ベースの時点で全部の Blueprint を登録しておく。まだ作っていない API は 501 を返す空ファイルにする。各担当は自分のファイルの中だけを直せばよく、登録の行で変更が衝突しない。

---

## 13. 画面側の部品どうしの連携

### 13.1 考え方

- JavaScript は `<script type="module">` で読み込み、`import` と `export` を使う。変換の道具はいらない。
- 部屋ページのデータは `room_state.js` だけが持つ。
- 部品は他の部品を直接呼ばず、**イベント**（何かが起きたという合図）で知らせる。担当者どうしが待たずに作れる。

### 13.2 `room_state.js` が持つもの

| 名前 | 内容 |
|---|---|
| `state.data` | `GET /api/rooms/<id>` の結果 |
| `state.links` | `GET /api/rooms/<id>/links` の結果 |
| `state.wall` | 今見ている壁 |
| `state.activeTag` | 光らせているタグ。なければ `null` |
| `reloadRoom()` | 部屋のデータとつながり（C4 ができてから）を取り直し、両方がそろってから `room:loaded` を出す |
| `setWall(wall)` | 壁を変え、`wall:changed` を出す |
| `setActiveTag(tag)` | 光らせるタグを変え、`tag:changed` を出す |

### 13.3 イベントの一覧

`document` に対して `CustomEvent` で出す。

| イベント | 出す所 | 受け取る所 | `detail` |
|---|---|---|---|
| `room:loaded` | `room_state.js` | 描画する部品の全部 | なし |
| `wall:changed` | `room_state.js` | 描画する部品の全部 | `{wall}` |
| `tag:changed` | `room_state.js` | `highlight.js`、`link_panel.js`、`knowledge_board.js`、`wall_navigation.js` | `{tag}` |
| `slot:open` | `draw_slots.js` | `slot_viewer.js` | `{slotId}` |
| `slot:edit` | `slot_viewer.js` | `slot_editor.js` | `{slotId}` |
| `slot:saved` | `slot_editor.js` | `connection_notice.js`、`save_thumbnail.js` | `{slotId, newConnections}` |
| `slot:viewer-ready` | `slot_viewer.js` | `comments.js`、`reactions.js` | `{slotId}` |
| `door:open` | `draw_wall.js`、`wall_navigation.js` | `door_menu.js` | なし |
| `settings:saved` | `settings_panel.js`、`avatar_panel.js` | `save_thumbnail.js` | なし |

枠を保存した後の流れ：`slot_editor.js` が `reloadRoom()` を待ち、終わってから `slot:saved` を出す。描き直した後に光らせるため、この順番を守る。

コメントとリアクションを変えた後も `reloadRoom()` を呼ぶ。写真の上の数は `room:loaded` で描き直す。開いている画面は閉じない。

### 13.4 部品の形

どの部品も `setup` で始まる関数を1つだけ公開し、`main.js` が最初に1回ずつ呼ぶ。

```javascript
// 機能: C7 つながった瞬間の知らせ
import { setActiveTag } from "./room_state.js";
import { showMessage } from "../common/message.js";

export function setupConnectionNotice() {
  document.addEventListener("slot:saved", (event) => {
    const [firstTag] = event.detail.newConnections;
    if (!firstTag) return;
    showMessage(`「${firstTag}」で知識と体験がつながりました`);
    setActiveTag(firstTag);
  });
}
```

ベースの時点で、`main.js` には全部の `setup` の呼び出しを書き、各ファイルには空の関数を置く。

### 13.5 部屋ページの部品が守る約束

別々に作った部品が、互いの表示を消したり隠したりしないための約束。

- **ステージに描く部品は、自分の層だけを描き直す。** `setup` の中で `createStageLayer(name)` を1回呼び、返ってきた要素の中だけを `replaceChildren()` で入れ替える。`#stage` 全体を入れ替えてはいけない。
- `main.js` が 7.6 の順に `setup` を呼ぶので、後から作った層ほど上に重なる。
- 位置は `placeOnStage(element, box)` で付ける。`box` は 7.1 の `left`、`top`、`width`、`height`（%）。どちらの関数も `stage_layout.js` にある。
- 層は押せない状態にし、その中のボタンだけを押せるようにする。上の層が下のボタンをふさがないようにするため。
- 枠のボタンには、クラス `slot` と `data-slot-id` を付ける。光らせる部品と数を出す部品は、これで枠を探す。
- ヘッダーのボタンは、`setup` の中で `#room-actions` に入れる。
- 編集に使うボタンには、クラス `needs-edit` を付ける。D4 が、見学専用の部屋でまとめて隠す。
- 同じタグをもう一度押して消すのは、押された部品が `setActiveTag(null)` を呼んで行う。

### 13.6 トップページと振り返りページのイベント

並び替えや絞り込みの値は URL に持たせる。イベントは「URL が変わったので読み直して」という合図に使う。

| イベント | 出す所 | 受け取る所 | `detail` |
|---|---|---|---|
| `rooms:reload` | `sort_filter.js`、`delete_room.js` | `room_list.js` | なし |
| `rooms:loaded` | `room_list.js` | `create_room.js`、`delete_room.js` | `{rooms, canCreateRoom, remainingSlots}` |
| `review:search` | `search_form.js` | `result_list.js` | なし |
| `review:loaded` | `result_list.js` | `search_form.js` | `{tags}` |

部屋のカードには `data-room-id` を付ける。`rooms:loaded` は、カードを並べ終わってから出す。

---

## 14. 機能ごとの詳細

API の入出力は10章、ファイルの置き場所は12章にある。ここには、動きと「できた」と言える条件を書く。

### 14.1 共通

#### S1 起動とデータベース接続

- `python app.py` で `http://127.0.0.1:8080` を開けるようにする。
- リクエストの前に `db.connect(reuse_if_open=True)`、終わりに `db.close()` を呼ぶ。
- `MAX_CONTENT_LENGTH` は30MB。部屋ファイルには複数の写真が入るため。
- **できた条件**：起動し、`instance/my_memory_room.db` に5つの表ができる。2回起動しても壊れない。

#### S2 見本書斎の自動作成

- `is_initial` の部屋が1つもないときだけ作る。
- `room_factory.create_room(title, genre)` が部屋と全部の枠を作る。A3 の増築でも同じ関数を使う。
- **できた条件**：空の状態で起動すると書斎が1つと見本が6つできる。もう一度起動しても増えない。

#### S3 部屋データの取得

- 10.3 の形で返す。全部の担当が使うので、ベースで完成させる。
- **できた条件**：書斎で6枠が返る。ない番号では 404 が返る。

#### S4 3ページの骨組み

- 3ページに見出しと「Hello World」を出す。
- 部屋ページには、枠の名前をボタンで並べた**仮の表示**を置く。押すと `slot:open` を出す。B3 ができるまで、C1 と C2 の担当はこれを使う。
- **できた条件**：3ページが開き、ブラウザのコンソールにエラーが出ない。

#### S5 通信、エラー表示、編集禁止の判定

- `api.js` の `requestJson(method, url, body)` は、失敗したときに API の文章を持つエラーを投げる。
- `message.js` の `showMessage(text, type)` は、画面の下に4秒間だけ文章を出す。
- `edit_guard.py` の `require_editable(room)` は、見学専用の部屋なら 403 にする。
- **できた条件**：501 を返す API を呼ぶと、画面に「まだ作っていない機能です。」と出る。

### 14.2 担当A

#### A1 部屋の一覧

- カードにサムネイル、名前、埋まった数、更新日時を出す。見学専用の部屋には「見学専用」の札を付ける。
- **できた条件**：書斎のカードが出て、押すと部屋へ移動する。

#### A2 並び替えと絞り込み

- 選び直すたびに API を呼ぶ。選んだ値は URL にも入れ、再読み込みしても残す。
- **できた条件**：枠を編集した部屋が「更新が新しい順」で先頭に来る。

#### A3 部屋の増築

- 増築できないときはボタンを押せなくし、残りの枠数を出す。
- 画面で止めるだけでなく、サーバーでも必ず確認する。
- **できた条件**：書斎が5枠だと 403、6枠だと作れる。作ったカフェの6枠は全部 `empty`。

#### A4 部屋の削除

- 確認の画面に部屋の名前と「元に戻せません」を出す。
- 画像ファイルは消さない（19章）。
- **できた条件**：部屋、枠、コメント、リアクション、ピンが全部消える。最初の書斎は 403。

#### A5 振り返り

- 6.5 の画面。タグを選ぶと、左に知識、右に体験を並べる。
- 押すと `/rooms/<room_id>?wall=<wall>&tag=<tag>&slot=<slot_id>` へ移動する。
- **できた条件**：2つの部屋にまたがる同じタグが並ぶ。見本、空き、見学専用の部屋は出ない。

#### A6 コメント

- `slot:viewer-ready` を受けて、コメントを読み込む。
- 名前は `author_name.js` がブラウザに覚えさせ、次から自動で入れる。
- 削除の前に確認する。
- **できた条件**：見学専用の部屋でも書ける。見本の枠では欄が出ない。`<b>` と書いても太字にならず、文字のまま出る。

#### A7 リアクション

- 4種類のボタンを出す。もう一度押すと外れる。名前が空なら、先に名前を入れてもらう。
- 部屋の中では、写真の右下に数を小さく出す。0件なら出さない。
- **できた条件**：同じ人が同じ種類を2回付けても1のまま。部屋の写真の上の数も変わる。

### 14.3 担当B

#### B1 壁の表示

- 7.6 の順番で、壁紙、背景、ドアを描く。見本の背景 SVG も作る。
- **できた条件**：3つの壁とカフェの正面が出る。壁紙が家具に隠されず、家具も壁紙に隠されない。

#### B2 矢印での視点移動

- 左 ⇄ 正面 ⇄ 右。端では、その先への矢印を出さない。
- 光らせているタグの枠が他の壁にあるとき、その方向の矢印に数を出す。
- **できた条件**：矢印とキーボードで動く。入力欄で ← を押しても壁は動かない。

#### B3 枠の表示

- 状態ごとの見た目は2章の表に合わせる。写真は枠いっぱいに切り抜く（`object-fit: cover`）。
- 写真がなければ、タイトルを書いた紙のカードを出す。
- 枠は `<button>` で作る。キーボードでも押せるようにするため。
- **できた条件**：4つの状態と「写真なし」が見分けられる。仮の表示を消しても C1 が動く。

#### B4 ドアからの部屋移動

- 自分の部屋と見学専用の部屋を分けて並べる。
- 増築できるときだけ「新しい部屋を作る」を出し、トップページへ移動する。
- **できた条件**：正面と右の壁のどちらのドアからも同じメニューが開く。

#### B5 壁紙と時計

- 選んだらすぐ保存して描き直す。時計は決まった絵で、針は動かさない。
- `settings_form.py` で確認する。B6 も同じ API を使う。
- **できた条件**：変えた後に再読み込みしても残る。見学専用の部屋では変えられない。

#### B6 アバター

- 用意した絵か、アップロードした画像を選ぶ。位置と吹き出しも変えられる。
- **できた条件**：左、中央、右、なしの4つが切り替わる。吹き出しの30文字が枠からはみ出さない。

#### B7 地図のピン

- 地図を押すと、その位置に名前を入れてピンを立てる。枠と結び付けると、ピンを押したときに枠が開く。
- **できた条件**：画面の大きさを変えてもピンの位置がずれない。

### 14.4 担当C

#### C1 枠の中身を見る

- 6.3 の画面。空きの枠なら、すぐ `slot:edit` を出す。
- 開き終わったら `slot:viewer-ready` を出す。
- **できた条件**：タグを押すと画面が閉じ、同じタグが光る。

#### C2 枠の編集

- 「保存」を押したら、画像を送り（D1）、返ってきた場所を入れて `PUT` を呼ぶ。
- エラーの `field` に合う入力欄の横に文章を出す。入力した内容は消さない。
- 保存中はボタンを押せなくする。
- **できた条件**：写真、日付、メモ、タグが再起動後も残る。見本の文章が混ざらない。

#### C3 タグの整形

- `normalize_tags(text) -> list[str]`。決まりは 9.1。
- **できた条件**：9.1 の表のとおりになる。6個目と21文字はエラーになる。

#### C4 つながりの計算

- `find_links(room) -> list[TagLink]`。決まりは 9.2 と 9.3。
- **できた条件**：9.3 の表の5つの例が全部合う。友達の部屋の枠が混ざらない。

#### C5 知識ボード

- 右の壁に、タグを「建築 知1 ⇄ 体1」の形で並べる。つながったタグには★を付ける。
- 全部入らないときは、ボードの中だけを上下に動かせるようにする。
- **できた条件**：最初の書斎で、建築とコーヒーに★が付き、旅行には付かない。

#### C6 同じタグを光らせる

- 光らせる枠に `is-linked`、それ以外に `is-dimmed` のクラスを付ける。色だけに頼らず、「知」「体」の印も出す。
- パネルに、他の壁と他の部屋にある枠を並べる。押すとその場所へ移動する。
- 同じタグをもう一度押すか、Esc キーで消える。
- **できた条件**：壁を移動しても光ったまま。URL の `tag` で開いても光る。

#### C7 つながった瞬間の知らせ

- 9.4 の計算をサーバーで行い、画面では 13.4 のコードのように知らせる。
- 2つ以上のタグが同時につながったときは、最初の1つを光らせ、文章には数を添える。
- **できた条件**：初めてつながったときだけ出る。同じ内容で保存し直しても出ない。

### 14.5 担当D

#### D1 画像の縮小とアップロード

- ブラウザで長い辺を1280pxまで縮め、JPEG（品質0.85）にして送る。元が PNG なら、透明を残すため PNG のまま送る。
- この作り直しで、写真に入っている**撮影場所の情報も消える**。
- iPhone の HEIC などブラウザが開けない画像は「この画像は開けません。JPEGかPNGにしてください。」と出す。
- サーバーでは拡張子と中身の先頭（JPEG、PNG、WebP の印）の両方を確認する。
- 保存名は `uuid4().hex` と拡張子。元のファイル名は使わない。
- **できた条件**：スマホの写真を送れる。拡張子だけ `.jpg` に変えた文章ファイルは 400。

#### D2 部屋ファイルの書き出し

- 書き出す前に「写真、メモ、日付、地図の場所が全部入ります」と確認を出す。
- ファイル名は `<部屋の名前>.myroom`。ファイル名に使えない文字は `_` に変える。
- **できた条件**：11.1 の項目が全部入っている。コメントは入っていない。

#### D3 部屋ファイルの読み込み

- 11.4 の手順で行う。必ず `is_imported = true`、`is_initial = false` にする。元が最初の書斎でも同じ。
- **できた条件**：書き出して読み込んだ部屋の内容が、元と全部同じ。壊れたファイルでは部屋が1つも増えない。

#### D4 見学専用の表示

- 上に「見学専用の部屋です」と出し、編集、見た目、部屋ファイルの書き出しのボタンを隠す。
- 隠すだけでなく、サーバー側の `require_editable` でも必ず止める。
- **できた条件**：編集の API を直接呼んでも 403 になる。コメントは書ける。

#### D5 PNG画像の書き出し

- `renderWall(context, wall)` が 7.6 の 1〜5 を `<canvas>` に描く。D6 も同じ関数を使う。
- 大きさは 1280×860。下の60pxに部屋の名前と日付を書く。
- リアクションの数も写真の右下に描く。
- **できた条件**：画面と同じ位置に全部の物が描かれる。日本語が文字化けしない。

#### D6 サムネイルの保存

- `slot:saved` と `settings:saved` のとき、正面の壁を 320×200 で描いて送る。
- 失敗しても編集の保存には影響させない。ただし、コンソールにエラーを出す。
- **できた条件**：正面の写真を変えて一覧に戻ると、サムネイルも変わっている。更新日時は変わらない。

#### D7 感想ファイルの書き出し

- 見学専用の部屋にだけボタンを出す。
- **できた条件**：11.2 の形のファイルができる。自分の部屋では 400。

#### D8 感想ファイルの読み込み

- `room_uid` が同じで、`is_imported` が `false` の部屋を探して追加する。
- 終わったら「コメント2件、リアクション3件を追加しました」と出す。
- **できた条件**：1台のPCで「書き出す → 見学用に読み込む → コメントする → 感想を書き出す → 読み込む」ができる。2回目は0件になる。

---

## 15. 安全とプライバシー

### 15.1 守ること

| 危険 | 対策 | 担当する機能 |
|---|---|---|
| 友達のファイルに悪い文字列が入っている | 画面に出すときは `textContent` を使う。`innerHTML` に利用者の文章を入れない | 全部 |
| 画像のふりをしたファイル | 拡張子と中身の両方を確認する。SVG は受け付けない | D1、D3 |
| `../` などで別の場所のファイルを指す | 保存名は必ず自分で作る。`image_path` は決まった形だけ認める | C2、D1 |
| 写真から自宅の場所が分かる | 送る前に画像を作り直し、位置情報を消す | D1 |
| 同じネットワークの他人に見られる | `127.0.0.1` だけで動かす。`0.0.0.0` にしない | S1 |
| 個人の写真が GitHub に載る | `instance/` と `static/uploads/` の中身を Git に入れない | S1 |

第10〜11回のアプリは `0.0.0.0` で動かしていた。今回は個人の写真を扱い、開発用の `debug=True` も使うので、自分のPCだけに限る。

### 15.2 デモとREADMEの写真

動画と README は他の班も見る。班員以外の顔、自宅の近く、学生証などが写った写真は使わない。

### 15.3 分かっていて受け入れること

- ログインがないので、コメントの名前は誰でも自由に名乗れる。
- 部屋ファイルを受け取った人は、中の写真とメモを取り出せる。渡す前の確認画面で知らせる。

### 15.4 生成AIの使い方（案）

資料は、生成AIの使用を強制しないことと、AIが作った所を分かるようにすることを求めている。

1. 使うかどうかは各自が決める。使わない人の作業が遅れても責めない。
2. 使ったら、ファイルの先頭とプルリクエストに書く。
3. 自分で説明できないコードはプルリクエストに出さない。
4. AIに渡すときは、この設計書の該当する章も一緒に渡す。

---

## 16. エラーの扱い

- 決まりに合わない入力は `ApiError(status, message, field=None)` を投げる。`app.py` が1か所で 10.1 の形に直して返す。
- 想定していないエラーは握りつぶさない。開発中は Flask のエラー画面をそのまま見る。
- 画面側では、API の失敗を必ず `showMessage` で知らせる。何も起きないように見える状態を作らない。
- エラーの文章には、何が悪いかと、どうすればよいかを書く。

---

## 17. テスト

Python 標準の `unittest` を使う。追加の道具はいらない。第10〜11回と同じ動かし方。

```bash
python -m unittest discover -s tests -v
```

- テストでは一時フォルダのデータベースを使い、自分の部屋のデータを壊さない。`tests/app_test_case.py` の `AppTestCase` を継承すると、自動でそうなる。
- 画像の保存先は、テストの間だけ一時フォルダに変える。
- 1機能につき `tests/test_<機能>.py` を1つ作る。

### 17.1 自動で確かめること

| ファイル | 機能 | 確かめること |
|---|---|---|
| `tests/test_project_rules.py` | 土台 | 先頭の記入、`innerHTML` の禁止、個人データの混入、1ファイル1API、JavaScript の import 先 |
| `tests/test_ai_review.py` | 土台 | Gemini レビューの依頼文、失敗時の動き、コメントの更新 |
| `tests/test_smoke.py` | S1〜S5 | 3ページが 200。5つの表がある。2回起動しても書斎は1つ。登録した URL が 10.2 の一覧と同じ |
| `tests/test_room_templates.py` | S2 | 位置が0〜100に収まる。重ならない。`slot_key` が重複しない |
| `tests/test_list_rooms.py` | A1、A2 | 3つの並び順。知らない値は 400 |
| `tests/test_create_room.py` | A3 | 書斎が5枠で 403、6枠で 201。予定だけの6枠でも 201 |
| `tests/test_delete_room.py` | A4 | 関係するデータが全部消える。最初の書斎は 403 |
| `tests/test_review.py` | A5 | 見本、空き、見学専用が出ない。4つの種類で絞れる |
| `tests/test_comments.py` | A6 | 空、200文字、201文字。見本の枠は 400 |
| `tests/test_reactions.py` | A7 | 付ける、外す、別の人は2になる |
| `tests/test_settings.py` | B5、B6 | 知らない壁紙と知らない項目は 400。見学専用は 403 |
| `tests/test_pins.py` | B7 | 0、100、-0.1、100.1。別の部屋の枠は 400 |
| `tests/test_update_slot.py` | C2 | 全部の項目が残る。40文字、41文字。ない画像は 400。見学専用は 403 |
| `tests/test_tags.py` | C3 | 9.1 の表。5個、6個、20文字、21文字 |
| `tests/test_links.py` | C4 | 9.3 の表の5つの例。友達の部屋が混ざらない |
| `tests/test_new_connections.py` | C7 | 初めてつながったときだけ返る。見本とのつながりは数えない |
| `tests/test_upload_image.py` | D1 | 3つの形式。偽の画像、SVG は 400。5MB超は 413 |
| `tests/test_myroom.py` | D2、D3 | 書き出して読み込むと同じ内容。壊れたファイルで部屋が増えない |
| `tests/test_view_only.py` | D4 | 見学専用の部屋では、編集の API が全部 403 |
| `tests/test_thumbnail.py` | D6 | 保存できる。更新日時は変わらない |
| `tests/test_reply.py` | D7、D8 | 1台のPCで往復できる。2回目は0件。宛先がなければ 404 |

### 17.2 手で確かめること

見た目と操作は手で確かめ、プルリクエストに画面の写真を付ける。

- [ ] 横幅1280pxと横幅900pxで、枠の位置がずれない
- [ ] キーボードだけで枠を開いて閉じられる
- [ ] Chrome と Safari の両方で PNG を書き出せる
- [ ] 1.4 の完成の条件を、最初から最後まで続けて行える

---

## 18. 授業要件との対応

「例」は、資料にあるお絵かきアプリの設計例。同じかそれ以上の複雑さがあれば変えてよいとされている。

| 資料の内容 | 種類 | この設計での対応 |
|---|---|---|
| 1から設計したオリジナルのアプリ | 要件 | 知識と体験を部屋でつなぐ |
| GUIを持つ（Webでもよい） | 要件 | Flask の Web アプリ |
| ダッシュボード（タイトル、更新日時、サムネイル、並び替え） | 例 | A1、A2、D6 |
| データの保存と読み込み | 例 | C2、D2、D3 |
| 画像の書き出し | 例 | D5 |
| データファイルと画像ファイルを拡張子で区別 | 例 | `.myroom`、`.myreply` と `.png` |
| 外部画像の読み込み | 例 | D1 |
| ダッシュボードのデータをDBに保存 | 例 | 8章 |
| レイヤーの作成と順序変更 | 例 | 対応するものはない。3つの壁、枠の状態、つながりの計算で同等の複雑さと考える |
| 各ページで Hello World、DBの表の決定、受け渡し方法の決定、main への push | 要件 | ベース（[PLAN.md](PLAN.md)） |
| README（タイトル、画面の画像か動画、機能、使い方、開発者向け） | 評価対象 | [PLAN.md](PLAN.md) の仕上げ |
| デモ動画 | 評価対象 | 4.5 |
| 生成AIが作った所を分かるようにする | 進め方 | 12.3、15.4 |

---

## 19. 作らないものと、分かっている制限

| 内容 | 理由 |
|---|---|
| 入れ替えた画像や消した部屋の画像ファイルは残る | 使っている画像を間違って消すほうが困る |
| 書き出した自分の部屋を、編集できる部屋として戻せない | 読み込みは見学専用と決めた。部屋の控えには使えない |
| 友達の部屋で、自分のコメントへの返事は見えない | 部屋ファイルにコメントを入れないため |
| スマホの縦画面での使いやすさは保証しない | 部屋の絵が横長のため。発表は PC で行う |
| 時計の針は動かない | 思い出の時間帯を示す飾りとする |
| 旅の部屋、趣味の部屋 | 時間が余れば、JSON と背景だけで足せる |
