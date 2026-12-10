"""0C 負責：AI 解讀層（ai_parser.py）的測試。

這一層不呼叫真的 AI：直接把「AI 可能的回覆」交給 parse_reply()，檢查整理出來的欄位。
上面兩個是老師的範例；請在「第一輪」「第二輪」下面加上你的測試。
"""
import pytest

import ai_parser


# ---------------- 範例（老師提供）----------------
def test_parse_standard_reply():
    result = ai_parser.parse_reply("登記|雨傘|圖書館", "我在圖書館撿到一把傘")
    assert result["action"] == "登記"
    assert result["category"] == "雨傘"


@pytest.mark.parametrize("reply, user_text, field, expected", [
    ("", "隨便說說", "action", "未知"),          # AI 沒回覆
])
def test_parse_reply_fields(reply, user_text, field, expected):
    assert ai_parser.parse_reply(reply, user_text)[field] == expected


# ---------------- 第一輪:請從這裡開始加 ----------------
def test_parse_reply_all_fields_and_no_item_id():
    """案例 1:正常回覆,四個欄位都要正確;話裡沒數字時 item_id 是 None。"""
    result = ai_parser.parse_reply("查詢|水壺|餐廳", "我在餐廳掉了水壺")
    assert result["action"] == "查詢"
    assert result["category"] == "水壺"
    assert result["location"] == "餐廳"
    assert result["item_id"] is None


def test_parse_reply_empty_reply_keeps_item_id():
    """案例 2:AI 沒回覆時三個欄位都退回「未知」,但編號仍從使用者原話取得。"""
    result = ai_parser.parse_reply("", "我要認領 3 號")
    assert result["action"] == "未知"
    assert result["category"] == "未知"
    assert result["location"] == "未知"
    assert result["item_id"] == 3

# ---------------- 第二輪：邊界與錯誤情況 ----------------

# ---------------- W12 第⼀輪 ----------------
@pytest.mark.parametrize("text, expected", [
("我要認領３號", "我要認領3號"),
("認領１２號", "認領12號"),
("沒有數字", "沒有數字"),
])
def test_w12_to_halfwidth_digits(text, expected):
    assert ai_parser.to_halfwidth_digits(text) == expected