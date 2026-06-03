# /// script
# requires-python = ">=3.11"
# dependencies = ["flet[all]>=0.84.0"]
# ///
import flet as ft


def main(page: ft.Page):
    def clicked(e):
        page.add(ft.Text("クリックされました"))

    page.add(
        ft.Button("Default", on_click=clicked),
        ft.FilledButton("Filled", on_click=clicked),
        ft.OutlinedButton("Outlined", on_click=clicked),
        ft.TextButton("Text", on_click=clicked),
        ft.IconButton(icon=ft.Icons.FAVORITE, on_click=clicked),
    )


ft.run(main)
