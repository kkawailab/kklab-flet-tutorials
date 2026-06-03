# /// script
# requires-python = ">=3.11"
# dependencies = ["flet[all]>=0.84.0"]
# ///
import flet as ft


def profile(name: str, role: str, icon: str, color: str) -> ft.Container:
    return ft.Container(
        col={"xs": 12, "md": 4},
        padding=16,
        border_radius=10,
        bgcolor=color,
        content=ft.Column([
            ft.Icon(icon, size=36),
            ft.Text(name, size=20, weight=ft.FontWeight.BOLD),
            ft.Text(role),
        ]),
    )


def main(page: ft.Page):
    page.title = "Profile cards"
    page.add(
        ft.ResponsiveRow(
            controls=[
                profile("Aoi", "分析担当", ft.Icons.INSIGHTS, ft.Colors.BLUE_100),
                profile("Ren", "設計担当", ft.Icons.BRUSH, ft.Colors.GREEN_100),
                profile("Mio", "実装担当", ft.Icons.CODE, ft.Colors.AMBER_100),
            ]
        )
    )


ft.run(main)
