import os
import requests
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent / ".env")

TOKEN = os.getenv("LINE_CHANNEL_ACCESS_TOKEN")
USER_ID = os.getenv("LINE_USER_ID")

def send_line(message):
    headers = {
        "Authorization": f"Bearer {TOKEN}"
    }

    body = {
        "to": USER_ID,
        "messages": [
            {"type": "text", "text": message}
        ]
    }

    response = requests.post(
        "https://api.line.me/v2/bot/message/push",
        headers=headers,
        json=body,
        timeout=10
    )

    response.raise_for_status()

if __name__ == "__main__":
    send_line("智慧防盜系統：LINE 通報測試成功")