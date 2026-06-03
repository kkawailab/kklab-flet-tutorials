# /// script
# requires-python = ">=3.11"
# dependencies = ["flet[all]>=0.84.0"]
# ///
import sqlite3
from pathlib import Path
import flet as ft


DB = Path("search_memo.db")


def connect() -> sqlite3.Connection:
    conn = sqlite3.connect(DB)
    conn.execute(
        "CREATE TABLE IF NOT EXISTS memos ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT, body TEXT NOT NULL)"
    )
    conn.commit()
    return conn


def main(page: ft.Page):
    page.title = "Search memo"
    conn = connect()

    body = ft.TextField(label="メモ", multiline=True, min_lines=2)
    query = ft.TextField(label="検索", hint_text="キーワード")
    results = ft.Column(spacing=6)

    def reload(e=None):
        results.controls.clear()
        q = f"%{query.value or ''}%"
        for (text,) in conn.execute(
            "SELECT body FROM memos WHERE body LIKE ? ORDER BY id DESC", (q,)
        ):
            results.controls.append(ft.Text(text))
        page.update()

    def add(e):
        if not (body.value or "").strip():
            return
        conn.execute("INSERT INTO memos(body) VALUES (?)", (body.value,))
        conn.commit()
        body.value = ""
        reload()

    query.on_change = reload
    page.add(body, ft.FilledButton("保存", on_click=add), query, results)
    reload()


ft.run(main)
