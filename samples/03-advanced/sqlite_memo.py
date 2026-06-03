# /// script
# requires-python = ">=3.11"
# dependencies = ["flet[all]>=0.84.0"]
# ///
import sqlite3
from pathlib import Path
import flet as ft


DB_PATH = Path("memo.db")


def init_db() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        "CREATE TABLE IF NOT EXISTS memos ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT, "
        "body TEXT NOT NULL, "
        "created_at TEXT DEFAULT CURRENT_TIMESTAMP)"
    )
    conn.commit()
    return conn


def main(page: ft.Page):
    page.title = "SQLite memo"
    conn = init_db()

    body = ft.TextField(label="メモ", multiline=True, min_lines=2)
    list_view = ft.ListView(expand=True, spacing=6)

    def reload():
        list_view.controls.clear()
        for mid, b, t in conn.execute(
            "SELECT id, body, created_at FROM memos ORDER BY id DESC"
        ):
            list_view.controls.append(
                ft.ListTile(
                    title=ft.Text(b),
                    subtitle=ft.Text(t),
                    trailing=ft.IconButton(
                        ft.Icons.DELETE,
                        on_click=lambda e, i=mid: delete(i),
                    ),
                )
            )
        page.update()

    def add(e):
        if body.value.strip():
            conn.execute("INSERT INTO memos(body) VALUES (?)", (body.value,))
            conn.commit()
            body.value = ""
            reload()

    def delete(mid):
        conn.execute("DELETE FROM memos WHERE id = ?", (mid,))
        conn.commit()
        reload()

    page.add(body, ft.FilledButton("保存", on_click=add), list_view)
    reload()


ft.run(main)
