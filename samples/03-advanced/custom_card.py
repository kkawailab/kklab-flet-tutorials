# /// script
# requires-python = ">=3.11"
# dependencies = ["flet[all]>=0.84.0"]
# ///
import flet as ft


class StatCard(ft.Card):
    def __init__(self, title: str, value: str, color):
        super().__init__()
        self.content = ft.Container(
            padding=20,
            width=200,
            content=ft.Column([
                ft.Text(title, size=14, color=ft.Colors.WHITE70),
                ft.Text(value, size=32, weight=ft.FontWeight.BOLD,
                        color=ft.Colors.WHITE),
            ]),
            bgcolor=color,
            border_radius=12,
        )


def main(page: ft.Page):
    page.title = "Custom card"
    page.add(
        ft.Row([
            StatCard("売上", "¥1,200,000", ft.Colors.BLUE_700),
            StatCard("ユーザー", "8,520", ft.Colors.GREEN_700),
            StatCard("コンバージョン", "3.4%", ft.Colors.DEEP_ORANGE_700),
        ])
    )


ft.run(main)
