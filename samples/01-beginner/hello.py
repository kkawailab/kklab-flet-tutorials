# /// script
# requires-python = ">=3.11"
# dependencies = ["flet[all]>=0.84.0"]
# ///

import flet as ft


def main(page: ft.Page):
    page.title = "Hello Flet"
    page.window.width = 480
    page.window.height = 320
    page.add(
        ft.Text("Hello, Flet!", size=32, weight=ft.FontWeight.BOLD),
        ft.Text("Python だけでクロスプラットフォーム GUI"),
    )


ft.run(main)
