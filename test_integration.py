"""0D（加分題 A）：整合測試。從「一句話」經過假 AI，一路測到資料庫。

上面是老師的範例；請加上你的測試。
"""
from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import service


# ---------------- 範例（老師提供）----------------
def test_register_by_sentence(db, fake_ai):
    ask = fake_ai({"我在餐廳撿到一張學生證": "登記|學生證|餐廳"})
    result = service.handle_message(db, "我在餐廳撿到一張學生證", "", ask)
    assert result["ok"] is True


# ---------------- 請從這裡開始加 ----------------
def test_register_then_query_by_sentence(db, fake_ai):
    """一句話登記後，再用一句話查詢，找得到剛登記的東西。"""
    ask = fake_ai({
        "圖書館桌上有一把雨傘": "登記|雨傘|圖書館",
        "幫我找看看有沒有雨傘": "查詢|雨傘|未知",
    })

    reg_result = service.handle_message(db, "圖書館桌上有一把雨傘", "", ask)
    assert reg_result["ok"] is True, reg_result

    query_result = service.handle_message(db, "幫我找看看有沒有雨傘", "", ask)
    assert query_result["ok"] is True, query_result
    assert "雨傘" in query_result["message"]


def test_claim_item_success_then_duplicate_claim_fails(db, fake_ai):
    """用一句話認領第 2 件成功；另一個人用同一句話認領就失敗。"""
    s1 = "教室桌上有一罐水壺"
    s2 = "餐廳桌上有一把雨傘"

    ask_reg = fake_ai({
        s1: "登記|水壺|教室",
        s2: "登記|雨傘|餐廳",
    })
    reg_1 = service.handle_message(db, s1, "", ask_reg)
    assert reg_1["ok"] is True, reg_1

    reg_2 = service.handle_message(db, s2, "", ask_reg)
    assert reg_2["ok"] is True, reg_2

    second_id = reg_2["data"]["id"]
    claim_sentence = f"我要認領 {second_id} 號雨傘"
    ask_claim = fake_ai({
        claim_sentence: f"認領|雨傘|未知|{second_id}",
    })

    first_claim = service.handle_message(db, claim_sentence, "王小明", ask_claim)
    assert first_claim["ok"] is True, first_claim
    assert str(second_id) in first_claim["message"]

    second_claim = service.handle_message(db, claim_sentence, "林小美", ask_claim)
    assert second_claim["ok"] is False, second_claim
    assert "已經被認領" in second_claim["message"]


def test_unrelated_sentence_handled_gracefully(db, fake_ai):
    """與系統無關的話（「幫我推薦晚餐」）。"""
    ask = fake_ai({
        "幫我推薦晚餐": "其他|未知|未知",
    })

    result = service.handle_message(db, "幫我推薦晚餐", "", ask)
    assert result["ok"] is False, result


def test_ai_returns_no_response_for_unmapped_sentence(db, fake_ai):
    """AI 沒有回覆（假 AI 的表上沒有這句話）。"""
    ask = fake_ai({
        "我在餐廳撿到一張學生證": "登記|學生證|餐廳",
    })

    result = service.handle_message(db, "這句話不在假 AI 的對照表裡", "", ask)
    assert result["ok"] is False, result


def test_blank_or_whitespace_only_input(db, fake_ai):
    """使用者什麼都沒打（只有空白）。"""
    ask = fake_ai({})

    result = service.handle_message(db, "   \n\t  ", "", ask)
    assert result["ok"] is False, result
    assert result["message"] == "請輸入內容。"