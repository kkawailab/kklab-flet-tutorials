# /// script
# requires-python = ">=3.11"
# dependencies = ["flet[all]>=0.84.0"]
# ///
import random
import flet as ft


COLORS = [
    ft.Colors.RED_200,
    ft.Colors.GREEN_200,
    ft.Colors.BLUE_200,
    ft.Colors.AMBER_200,
    ft.Colors.PURPLE_200,
]


def main(page: ft.Page):
    page.title = "Random color"

    box = ft.Container(
        content=ft.Text("色が変わります", size=20),
        width=260,
        height=140,
        alignment=ft.Alignment(0, 0),
        border_radius=12,
        bgcolor=ft.Colors.BLUE_200,
    )

    def change_color(e):
        box.bgcolor = random.choice(COLORS)
        page.update()

    page.add(box, ft.FilledButton("背景色を変える", on_click=change_color))


ft.run(main)
