# /// script
# requires-python = ">=3.11"
# dependencies = ["flet[all]>=0.84.0"]
# ///
import flet as ft


def main(page: ft.Page):
    page.title = "Theme demo"

    def toggle(e):
        page.theme_mode = (
            ft.ThemeMode.DARK
            if page.theme_mode == ft.ThemeMode.LIGHT
            else ft.ThemeMode.LIGHT
        )
        page.update()

    page.theme_mode = ft.ThemeMode.LIGHT
    page.add(
        ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            controls=[
                ft.Text("ライト/ダーク切替えサンプル", size=20),
                ft.IconButton(ft.Icons.BRIGHTNESS_6, on_click=toggle),
            ],
        ),
        ft.Card(
            content=ft.Container(
                ft.Column([
                    ft.Text("カードの中身", size=18),
                    ft.Text("テーマに従って自動で配色が変わる"),
                ]),
                padding=20,
            )
        ),
    )


ft.run(main)
