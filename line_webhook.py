import os
import hmac
import hashlib
import base64
import sqlite3
import requests

from flask import Flask, request, abort
from pathlib import Path
from dotenv import load_dotenv
from database import init_db, set_armed, get_armed

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env", override=True)

TOKEN = os.getenv("LINE_CHANNEL_ACCESS_TOKEN")
SECRET = os.getenv("LINE_CHANNEL_SECRET")
USER_ID = os.getenv("LINE_USER_ID")

app = Flask(__name__)


def get_history():
    with sqlite3.connect(BASE_DIR / "security.db") as conn:
        rows = conn.execute(
            "SELECT id, time, event FROM events "
            "ORDER BY id DESC LIMIT 5"
        ).fetchall()

    if not rows:
        return "目前沒有入侵紀錄"

    text = "最近五筆入侵紀錄：\n"

    for row in rows:
        text += f"\n編號：{row[0]}\n"
        text += f"時間：{row[1]}\n"
        text += f"事件：{row[2]}\n"

    return text


def reply_message(reply_token, message):
    headers = {
        "Authorization": f"Bearer {TOKEN}"
    }

    body = {
        "replyToken": reply_token,
        "messages": [
            {
                "type": "text",
                "text": message
            }
        ]
    }

    response = requests.post(
        "https://api.line.me/v2/bot/message/reply",
        headers=headers,
        json=body,
        timeout=10
    )

    response.raise_for_status()


@app.route("/callback", methods=["POST"])
def callback():
    body = request.get_data()

    signature = request.headers.get(
        "X-Line-Signature", ""
    )

    expected = base64.b64encode(
        hmac.new(
            SECRET.encode(),
            body,
            hashlib.sha256
        ).digest()
    ).decode()

    if not hmac.compare_digest(signature, expected):
        abort(400)

    data = request.get_json()

    for event in data.get("events", []):

        source = event.get("source", {})

        if source.get("userId") != USER_ID:
            continue

        if source.get("type") != "user":
            continue

        if event.get("type") != "message":
            continue

        if event["message"].get("type") != "text":
            continue

        command = event["message"]["text"].strip().lower()

        if command == "arm":
            set_armed(True)
            message = "已設定開啟防盜監控"

        elif command == "disarm":
            set_armed(False)
            message = "已設定解除防盜監控"

        elif command == "status":
            if get_armed():
                message = "防盜設定：開啟"
            else:
                message = "防盜設定：解除"

        elif command == "history":
            message = get_history()

        else:
            message = (
                "智慧防盜系統操作指令\n\n"
                "arm：開啟防盜監控\n"
                "disarm：解除防盜監控\n"
                "status：查詢防盜狀態\n"
                "history：查詢最近五筆入侵紀錄\n"
                "help：顯示操作指令"
            )

        reply_message(event["replyToken"], message)

    return "OK"


if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=5000)