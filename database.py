import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "security.db"


def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                time TEXT NOT NULL,
                event TEXT NOT NULL
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS settings (
                id INTEGER PRIMARY KEY,
                armed INTEGER NOT NULL
            )
        """)

        conn.execute("""
            INSERT OR IGNORE INTO settings (id, armed)
            VALUES (1, 1)
        """)


def save_event(now, event):
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            INSERT INTO events (time, event)
            VALUES (?, ?)
        """, (now, event))


def set_armed(armed):
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            UPDATE settings SET armed = ?
            WHERE id = 1
        """, (int(armed),))


def get_armed():
    with sqlite3.connect(DB_PATH) as conn:
        row = conn.execute("""
            SELECT armed FROM settings WHERE id = 1
        """).fetchone()

    return bool(row[0])


if __name__ == "__main__":
    init_db()
    print("資料庫初始化成功")
    print("防盜狀態：", get_armed())