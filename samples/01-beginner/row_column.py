# /// script
# requires-python = ">=3.11"
# dependencies = ["flet[all]>=0.84.0"]
# ///
import flet as ft


def main(page: ft.Page):
    page.add(
        ft.Column(
            spacing=12,
            controls=[
                ft.Text("上の行"),
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.FilledButton("左"),
                        ft.FilledButton("中"),
                        ft.FilledButton("右"),
                    ],
                ),
                ft.Text("下のテキスト"),
            ],
        )
    )


ft.run(main)
