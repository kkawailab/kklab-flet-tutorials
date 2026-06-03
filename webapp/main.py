# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "flet[all]>=0.84.0",
#   "flet-charts>=0.84.0",
#   "pandas>=2.2",
#   "matplotlib>=3.8",
# ]
# ///
"""Flet チュートリアル収録アプリの統合 Web 版.

チュートリアル（flet-tutorial.pdf）に掲載した各アプリを，
ルーティングで 1 つの Web アプリにまとめたもの。
トップ画面のメニューから各アプリへ遷移し，AppBar の戻るボタンで
メニューへ戻れる。

起動:
    uv run webapp/main.py
ブラウザが自動で開き， http://localhost:<port> で表示される。
"""
import io
import os
import sqlite3
from pathlib import Path

import flet as ft


# =====================================================================
#  共通ヘルパ
# =====================================================================
def app_bar(page: ft.Page, title: str) -> ft.AppBar:
    """各アプリ画面共通の AppBar（メニューへ戻る導線つき）。"""
    return ft.AppBar(
        leading=ft.IconButton(
            ft.Icons.ARROW_BACK,
            tooltip="メニューへ戻る",
            on_click=lambda e: page.navigate("/"),
        ),
        leading_width=48,
        title=ft.Text(title),
        center_title=False,
        bgcolor=ft.Colors.SURFACE_CONTAINER_HIGHEST,
    )


# =====================================================================
#  トップメニュー
# =====================================================================
MENU = [
    ("/counter", ft.Icons.ADD_CIRCLE_OUTLINE, "カウンタ",
     "イベントと状態管理の基本サンプル"),
    ("/theme", ft.Icons.BRIGHTNESS_6, "テーマ切替え",
     "ライト／ダークを切り替える基本サンプル"),
    ("/todo", ft.Icons.CHECK_BOX_OUTLINED, "応用 1：ToDo",
     "SQLite 永続化つきタスク管理"),
    ("/calc", ft.Icons.CALCULATE_OUTLINED, "応用 2：電卓",
     "ボタン入力と内部状態の更新"),
    ("/memo", ft.Icons.EDIT_NOTE, "応用 3：Markdown メモ",
     "編集とプレビューを左右に並べる"),
    ("/dashboard", ft.Icons.INSERT_CHART_OUTLINED, "応用 4：ダッシュボード",
     "Pandas + Matplotlib による可視化"),
    ("/chat", ft.Icons.CHAT_BUBBLE_OUTLINE, "応用 5：チャット UI",
     "メッセージを部品として一覧へ追加"),
]


def view_home(page: ft.Page) -> ft.View:
    tiles = [
        ft.Card(
            content=ft.ListTile(
                leading=ft.Icon(icon),
                title=ft.Text(title, weight=ft.FontWeight.BOLD),
                subtitle=ft.Text(desc),
                trailing=ft.Icon(ft.Icons.CHEVRON_RIGHT),
                on_click=lambda e, r=route: page.navigate(r),
            )
        )
        for route, icon, title, desc in MENU
    ]
    return ft.View(
        route="/",
        appbar=ft.AppBar(
            title=ft.Text("Flet チュートリアル アプリ集"),
            center_title=False,
            bgcolor=ft.Colors.SURFACE_CONTAINER_HIGHEST,
        ),
        scroll=ft.ScrollMode.AUTO,
        controls=[
            ft.Container(
                ft.Column(
                    [
                        ft.Text(
                            "チュートリアル収録アプリを Web で試せます。",
                            size=16,
                        ),
                        *tiles,
                    ],
                    spacing=10,
                ),
                padding=16,
                width=720,
            ),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
    )


# =====================================================================
#  基本サンプル：カウンタ
# =====================================================================
def view_counter(page: ft.Page) -> ft.View:
    count = ft.Text("0", size=64, weight=ft.FontWeight.BOLD)

    def add(e):
        count.value = str(int(count.value) + 1)
        page.update()

    def reset(e):
        count.value = "0"
        page.update()

    return ft.View(
        route="/counter",
        appbar=app_bar(page, "カウンタ"),
        vertical_alignment=ft.MainAxisAlignment.CENTER,
        controls=[
            ft.Row(alignment=ft.MainAxisAlignment.CENTER, controls=[count]),
            ft.Row(
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=12,
                controls=[
                    ft.FilledButton("＋1", on_click=add),
                    ft.OutlinedButton("リセット", on_click=reset),
                ],
            ),
        ],
    )


# =====================================================================
#  基本サンプル：テーマ切替え
# =====================================================================
def view_theme(page: ft.Page) -> ft.View:
    def toggle(e):
        page.theme_mode = (
            ft.ThemeMode.DARK
            if page.theme_mode == ft.ThemeMode.LIGHT
            else ft.ThemeMode.LIGHT
        )
        page.update()

    return ft.View(
        route="/theme",
        appbar=app_bar(page, "テーマ切替え"),
        controls=[
            ft.Container(
                ft.Column(
                    [
                        ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            controls=[
                                ft.Text("ライト/ダーク切替えサンプル", size=20),
                                ft.IconButton(
                                    ft.Icons.BRIGHTNESS_6, on_click=toggle
                                ),
                            ],
                        ),
                        ft.Card(
                            content=ft.Container(
                                ft.Column(
                                    [
                                        ft.Text("カードの中身", size=18),
                                        ft.Text("テーマに従って自動で配色が変わる"),
                                    ]
                                ),
                                padding=20,
                            )
                        ),
                    ]
                ),
                padding=16,
            ),
        ],
    )


# =====================================================================
#  応用 1：ToDo アプリ
# =====================================================================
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


def view_todo(page: ft.Page) -> ft.View:
    app = TodoApp(page)
    container = ft.Container(app.view(), padding=16, expand=True)
    app.reload()
    return ft.View(
        route="/todo",
        appbar=app_bar(page, "応用 1：ToDo"),
        controls=[container],
    )


# =====================================================================
#  応用 2：電卓
# =====================================================================
class Calculator:
    def __init__(self):
        self.expr = ""
        self.display = ft.Text("0", size=42, text_align=ft.TextAlign.RIGHT,
                               weight=ft.FontWeight.BOLD)

    def press(self, key: str):
        if key == "C":
            self.expr = ""
        elif key == "=":
            try:
                # デモ用。実アプリでは専用パーサで式を評価する。
                safe = (
                    len(self.expr) <= 80
                    and "**" not in self.expr
                    and all(c in "0123456789.+-*/()" for c in self.expr)
                )
                if safe:
                    self.expr = str(eval(self.expr, {"__builtins__": {}}, {}))
                else:
                    self.expr = "Err"
            except Exception:
                self.expr = "Err"
        else:
            if self.expr in ("0", "Err"):
                self.expr = ""
            self.expr += key
        self.display.value = self.expr or "0"


def view_calc(page: ft.Page) -> ft.View:
    calc = Calculator()

    def click(e):
        calc.press(e.control.data)
        page.update()

    def btn(label, color=None, expand=1):
        return ft.FilledButton(
            label, data=label, on_click=click,
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=8),
                bgcolor=color,
            ),
            expand=expand,
        )

    rows = [
        ["C", "(", ")", "/"],
        ["7", "8", "9", "*"],
        ["4", "5", "6", "-"],
        ["1", "2", "3", "+"],
        ["0", ".", "="],
    ]

    grid = ft.Column(
        controls=[
            ft.Container(
                content=calc.display,
                alignment=ft.Alignment(1, 0),
                padding=16,
                height=90,
            ),
        ]
    )
    for row in rows:
        grid.controls.append(
            ft.Row(controls=[btn(k) for k in row], spacing=6)
        )

    return ft.View(
        route="/calc",
        appbar=app_bar(page, "応用 2：電卓"),
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Container(grid, width=320, padding=16),
        ],
    )


# =====================================================================
#  応用 3：Markdown メモ
# =====================================================================
SAMPLE = """\
# メモ

これは **Flet** で書いた *Markdown* メモアプリです。

- 左で編集
- 右でプレビュー

```python
print("hello")
```
"""


def view_memo(page: ft.Page) -> ft.View:
    editor = ft.TextField(
        value=SAMPLE,
        multiline=True,
        expand=True,
        text_style=ft.TextStyle(font_family="Courier"),
        border_color=ft.Colors.TRANSPARENT,
    )
    preview = ft.Markdown(
        SAMPLE,
        selectable=True,
        extension_set=ft.MarkdownExtensionSet.GITHUB_WEB,
        code_theme="atom-one-dark",
    )

    def on_change(e):
        preview.value = editor.value
        page.update()

    editor.on_change = on_change

    return ft.View(
        route="/memo",
        appbar=app_bar(page, "応用 3：Markdown メモ"),
        controls=[
            ft.Row(
                expand=True,
                controls=[
                    ft.Container(editor, expand=1, padding=12,
                                 bgcolor=ft.Colors.GREY_100),
                    ft.VerticalDivider(width=1),
                    ft.Container(preview, expand=1, padding=12),
                ],
            )
        ],
    )


# =====================================================================
#  応用 4：データ可視化ダッシュボード
# =====================================================================
CSV = """\
year,gdp,cpi
2018,548.4,100.0
2019,557.9,100.5
2020,539.0,100.5
2021,549.1,100.3
2022,556.4,102.8
2023,569.0,106.3
2024,576.0,108.7
2025,583.3,110.4
"""


def view_dashboard(page: ft.Page) -> ft.View:
    # 重い依存（pandas / matplotlib / flet-charts）は遷移時にだけ読み込む。
    import flet_charts as fch
    import matplotlib.pyplot as plt
    import pandas as pd

    df = pd.read_csv(io.StringIO(CSV))

    series_sel = ft.Dropdown(
        label="表示する系列",
        value="gdp",
        options=[
            ft.DropdownOption("gdp", "実質 GDP (兆円)"),
            ft.DropdownOption("cpi", "消費者物価指数"),
        ],
    )
    chart_holder = ft.Container(expand=True)

    def draw():
        fig, ax = plt.subplots(figsize=(6, 4))
        col = series_sel.value
        ax.plot(df["year"], df[col], marker="o")
        ax.set_xlabel("Year")
        ax.set_ylabel(col.upper())
        ax.grid(True)
        chart_holder.content = fch.MatplotlibChart(figure=fig, expand=True)
        page.update()

    series_sel.on_select = lambda e: draw()

    body = ft.Column(
        expand=True,
        scroll=ft.ScrollMode.AUTO,
        controls=[
            ft.Row([series_sel]),
            chart_holder,
            ft.DataTable(
                columns=[ft.DataColumn(ft.Text(c)) for c in df.columns],
                rows=[
                    ft.DataRow(cells=[ft.DataCell(ft.Text(str(v))) for v in row])
                    for row in df.itertuples(index=False)
                ],
            ),
        ],
    )
    draw()

    return ft.View(
        route="/dashboard",
        appbar=app_bar(page, "応用 4：ダッシュボード"),
        controls=[ft.Container(body, padding=16, expand=True)],
    )


# =====================================================================
#  応用 5：チャット風 UI
# =====================================================================
class Message:
    def __init__(self, user: str, text: str):
        self.user = user
        self.text = text


class ChatMessage(ft.Row):
    def __init__(self, msg: Message):
        super().__init__()
        is_user = msg.user == "You"
        self.alignment = (ft.MainAxisAlignment.END
                          if is_user else ft.MainAxisAlignment.START)
        self.controls = [
            ft.Container(
                content=ft.Column([
                    ft.Text(msg.user, size=12, color=ft.Colors.GREY_700),
                    ft.Text(msg.text, selectable=True),
                ]),
                padding=10,
                bgcolor=(ft.Colors.BLUE_50 if is_user else ft.Colors.GREY_100),
                border_radius=10,
                width=320,
            )
        ]


def view_chat(page: ft.Page) -> ft.View:
    chat = ft.Column(expand=True, scroll=ft.ScrollMode.AUTO, spacing=8)
    entry = ft.TextField(hint_text="メッセージを入力", expand=True,
                         on_submit=lambda e: send(None))

    def send(_):
        text = entry.value.strip()
        if not text:
            return
        chat.controls.append(ChatMessage(Message("You", text)))
        # 簡単なエコー応答
        chat.controls.append(
            ChatMessage(Message("Bot", f"あなたは「{text}」と書きました"))
        )
        entry.value = ""
        page.update()

    return ft.View(
        route="/chat",
        appbar=app_bar(page, "応用 5：チャット UI"),
        controls=[
            ft.Container(chat, expand=True, padding=10,
                         bgcolor=ft.Colors.WHITE),
            ft.Row([entry, ft.IconButton(ft.Icons.SEND, on_click=send)]),
        ],
    )


# =====================================================================
#  ルーティング
# =====================================================================
ROUTES = {
    "/counter": view_counter,
    "/theme": view_theme,
    "/todo": view_todo,
    "/calc": view_calc,
    "/memo": view_memo,
    "/dashboard": view_dashboard,
    "/chat": view_chat,
}


def main(page: ft.Page):
    page.title = "Flet チュートリアル アプリ集"
    page.theme_mode = ft.ThemeMode.LIGHT

    def route_change(e: "ft.RouteChangeEvent | None" = None):
        page.views.clear()
        page.views.append(view_home(page))
        builder = ROUTES.get(page.route)
        if builder is not None:
            page.views.append(builder(page))
        page.update()

    def view_pop(e: "ft.ViewPopEvent"):
        if e.view is not None:
            page.views.remove(e.view)
        top = page.views[-1]
        page.navigate(top.route)

    page.on_route_change = route_change
    page.on_view_pop = view_pop
    route_change()


if __name__ == "__main__":
    ft.run(
        main,
        view=ft.AppView.WEB_BROWSER,
        port=int(os.getenv("PORT", "8550")),
    )
