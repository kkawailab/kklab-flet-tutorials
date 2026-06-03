# /// script
# requires-python = ">=3.11"
# dependencies = ["flet[all]>=0.84.0"]
# ///
import flet as ft


def main(page: ft.Page):
    page.title = "Counter"
    page.theme_mode = ft.ThemeMode.LIGHT

    count = ft.Text("0", size=64, weight=ft.FontWeight.BOLD)

    def add(e):
        count.value = str(int(count.value) + 1)
        page.update()

    def reset(e):
        count.value = "0"
        page.update()

    page.add(
        ft.Row(
            alignment=ft.MainAxisAlignment.CENTER,
            controls=[count],
        ),
        ft.Row(
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=12,
            controls=[
                ft.FilledButton("＋1", on_click=add),
                ft.OutlinedButton("リセット", on_click=reset),
            ],
        ),
    )


ft.run(main)
