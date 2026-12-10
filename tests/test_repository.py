"""0A 負責：資料存取層（repository.py）的測試。

上面兩個是老師的範例；請在「第一輪」「第二輪」下面加上你的測試。
提示：sample_db 裡有 1 號雨傘（圖書館）、2 號水壺（餐廳）、3 號雨傘（教室）。
"""
import pytest

import repository


# ---------------- 範例（老師提供）----------------
def test_add_item_returns_new_id(db):
    assert repository.add_item(db, "雨傘", "圖書館", "黑傘") == 1


def test_get_item_not_found_returns_none(db):
    assert repository.get_item(db, 99) is None


# ---------------- 第一輪：請從這裡開始加 ----------------

def test_add_item_then_get_item_returns_same_data(db):
    item_id = repository.add_item(db, "雨傘", "圖書館", "黑傘")

    item = repository.get_item(db, item_id)

    assert item == {
        "id": item_id,
        "category": "雨傘",
        "location": "圖書館",
        "description": "黑傘",
        "status": "待認領",
        "claimer": None,
    }

def test_find_items_by_category_excludes_claimed(sample_db):
    assert repository.mark_claimed(sample_db, 1, "小明") is True

    items = repository.find_items(sample_db, category="雨傘")

    assert items == [{"id": 3, "category": "雨傘", "location": "教室"}]

# ---------------- 第二輪：邊界與錯誤情況 ----------------

# ---------------- W12 第⼀輪 ----------------
def test_w12_category_stats_after_claim(sample_db):
    repository.mark_claimed(sample_db, 1, "⼩明")
    stats = {s["類別"]: s for s in repository.category_stats(sample_db)}
    assert stats["⾬傘"]["總件數"] == 2
    assert stats["⾬傘"]["已認領"] == 1
    assert stats["⾬傘"]["待認領"] == 2