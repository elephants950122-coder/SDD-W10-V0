"""0B 負責：商業規則層（service.py）的測試。

上面兩個是老師的範例；請在「第一輪」「第二輪」下面加上你的測試。
提示：service 的每個函式都回傳 {"ok": ..., "message": ..., "data": ...}，大多只要檢查 ["ok"]。
"""
import pytest

import service


# ---------------- 範例（老師提供）----------------
def test_report_found_normal(db):
    assert service.report_found(db, "雨傘", "圖書館")["ok"] is True


@pytest.mark.parametrize("item_id, claimer, expected_ok", [
    (1, "王小明", True),      # 正常：認領 1 號
    (99, "王小明", False),    # 錯誤：沒有 99 號
])
def test_claim(sample_db, item_id, claimer, expected_ok):
    assert service.claim(sample_db, item_id, claimer)["ok"] is expected_ok


# ---------------- 第一輪：請從這裡開始加 ----------------
# ---------------- 第一輪：請從這裡開始加 ----------------
def test_report_found_saved_and_searchable(db):
    result = service.report_found(db, "水壺", "餐廳", "藍色保溫瓶")
    assert result["ok"] is True
    new_id = result["data"]["id"]
    assert isinstance(new_id, int)

    # 登記後應該查得到這筆
    found = service.search(db, category="水壺")
    ids = [it["id"] for it in found["data"]["items"]]
    assert new_id in ids


@pytest.mark.parametrize("length, expected_ok", [
    (50, True),    # 剛好 50 字：在「50 字以內」，應該通過
    (51, False),   # 51 字：超過，應該被擋
])
def test_report_found_description_length_boundary(db, length, expected_ok):
    description = "字" * length
    result = service.report_found(db, "雨傘", "圖書館", description)
    assert result["ok"] is expected_ok

# ---------------- 第二輪：邊界與錯誤情況 ----------------
