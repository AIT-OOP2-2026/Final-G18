"""リアクションの種類の一覧。

機能: S3 部屋データの取得（A7 でも使う）
生成AI: 全部
人間の確認: 未
"""

REACTION_KINDS = [
    {"kind": "like", "emoji": "👍", "label": "いいね"},
    {"kind": "want_to_go", "emoji": "🚶", "label": "行ってみたい"},
    {"kind": "learned", "emoji": "💡", "label": "勉強になった"},
    {"kind": "been_there", "emoji": "🙌", "label": "私も行った"},
]
REACTION_KIND_NAMES = [item["kind"] for item in REACTION_KINDS]
