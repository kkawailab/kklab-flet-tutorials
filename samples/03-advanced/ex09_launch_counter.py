# /// script
# requires-python = ">=3.11"
# dependencies = ["flet[all]>=0.84.0"]
# ///
import flet as ft


async def main(page: ft.Page):
    page.title = "Launch counter"

    prefs = ft.SharedPreferences()
    key = "tutorial.launch_count"
    count = (await prefs.get(key) or 0) + 1
    await prefs.set(key, count)

    page.add(
        ft.Text(f"起動回数: {count}", size=28,
                weight=ft.FontWeight.BOLD),
        ft.Text("値は SharedPreferences に保存されています。"),
    )


ft.run(main)
