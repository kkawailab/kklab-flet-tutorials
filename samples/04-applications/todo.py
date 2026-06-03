# /// script
# requires-python = ">=3.11"
# dependencies = ["flet[all]>=0.84.0"]
# ///
import sqlite3
from pathlib import Path
import flet as ft


DB = Path("todo.db")


def open_db() -> sqlite3.Connection:
    conn = sqlite3.connect(DB)
    conn.execute(
        "CREATE TABLE IF NOT EXISTS todos ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT, "
        "body TEXT NOT NULL, done INTEGER NOT NULL DEFAULT 0)"
    )
    conn.commit()
    return conn


class TodoApp:
    def __init__(self, page: ft.Page):
        self.page = page
        self.conn = open_db()
        self.filter = "all"

        self.input_ = ft.TextField(
            hint_text="新しいタスクを入力", expand=True,
            on_submit=self.add,
        )
        self.list_ = ft.Column(spacing=6, expand=True, scroll=ft.ScrollMode.AUTO)
        self.tabs = ft.Tabs(
            selected_index=0,
            length=3,
            content=ft.TabBar(
                tabs=[
                    ft.Tab(label="すべて"),
                    ft.Tab(label="未完了"),
                    ft.Tab(label="完了"),
                ]
            ),
            on_change=self.change_filter,
        )

    def view(self):
        return ft.Column(
            expand=True,
            controls=[
                ft.Row([self.input_,
                        ft.FilledButton("追加", on_click=self.add)]),
                self.tabs,
                self.list_,
            ],
        )

    def change_filter(self, e):
        self.filter = {0: "all", 1: "active", 2: "done"}[self.tabs.selected_index]
        self.reload()

    def reload(self):
        sql = "SELECT id, body, done FROM todos"
        if self.filter == "active":
            sql += " WHERE done = 0"
        elif self.filter == "done":
            sql += " WHERE done = 1"
        sql += " ORDER BY id DESC"

        self.list_.controls.clear()
        for tid, body, done in self.conn.execute(sql):
            cb = ft.Checkbox(value=bool(done))
            cb.on_change = lambda e, i=tid: self.toggle(i, e.control.value)
            self.list_.controls.append(
                ft.Row([
                    cb,
                    ft.Text(body, expand=True,
                            style=ft.TextStyle(
                                decoration=ft.TextDecoration.LINE_THROUGH
                                if done else None)),
                    ft.IconButton(ft.Icons.DELETE,
                                  on_click=lambda e, i=tid: self.delete(i)),
                ])
            )
        self.page.update()

    def add(self, e):
        if not self.input_.value.strip():
            return
        self.conn.execute("INSERT INTO todos(body) VALUES (?)",
                          (self.input_.value.strip(),))
        self.conn.commit()
        self.input_.value = ""
        self.reload()

    def toggle(self, tid, value):
        self.conn.execute("UPDATE todos SET done = ? WHERE id = ?",
                          (1 if value else 0, tid))
        self.conn.commit()
        self.reload()

    def delete(self, tid):
        self.conn.execute("DELETE FROM todos WHERE id = ?", (tid,))
        self.conn.commit()
        self.reload()


def main(page: ft.Page):
    page.title = "ToDo"
    page.theme_mode = ft.ThemeMode.SYSTEM
    page.window.width = 480
    page.window.height = 640
    app = TodoApp(page)
    page.add(app.view())
    app.reload()


ft.run(main)
