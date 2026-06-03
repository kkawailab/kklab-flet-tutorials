# /// script
# requires-python = ">=3.11"
# dependencies = ["flet[all]>=0.84.0"]
# ///
import flet as ft


def main(page: ft.Page):
    def close(e):
        page.pop_dialog()

    dlg = ft.AlertDialog(
        modal=True,
        title=ft.Text("確認"),
        content=ft.Text("本当に削除してよいですか？"),
        actions=[
            ft.TextButton("キャンセル", on_click=close),
            ft.FilledButton("削除", on_click=close),
        ],
    )

    page.add(ft.Button("削除", on_click=lambda _: page.show_dialog(dlg)))


ft.run(main)
